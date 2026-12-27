# 同一张至多六维的表上的四点与两份梯度

研究推导，待复核。有限无场铁磁单位球面图、整数 $N\ge3$。从[两份行列式](../inequality/frame.md#结论)只取二阶，将不带重权与带总磁矩平方重权的所有点对写在**同一份未再改权**的矩阵上。即使没有[逐点压低一阶](../inequality/compress.md#同一压缩关系)的相容公式也可用。结果给出两个梯度商的比较问题，尚未证明所需方向。

## 共同的表

记 $S=\sum_i s_i$，$C_{ij}=s_i\cdot s_j$，$s_f=\sum_i f_i s_i$，各列系数可带任意实号。设
$$
    H_2=\langle |S|^2\rangle,\qquad H_4=\langle |S|^4\rangle,
    \qquad \tau=\frac{N-2}{N+2}.
$$
存在一张随机实向量表 $v_i=(a_i,b_i)\in\mathbb R\oplus\mathbb R^k$，
$$
          a_i\ge|b_i|,\quad \sum_i a_i=1,\quad \sum_i b_i=0,
          \qquad k\le5.
$$
写 $v_f=\sum_i f_i v_i$，定义
$$
       L(f,g)=a_f a_g-b_f\cdot b_g,\qquad
       d_i=L(i,i),\qquad p_i=(a_i,\sqrt\tau\, b_i).
$$
点标即单位列。对任意四列同时有
$$
 \boxed{\quad
  \frac{\langle (s_f\cdot s_g)(s_u\cdot s_w)\rangle}{H_4}
   =\mathbb E\left[
      \frac{1+\tau}{2}\{L(f,u)L(g,w)+L(f,w)L(g,u)\}
                      -\tau L(f,g)L(u,w)\right] .
       \quad}                                                      \tag{1}
$$
特别地，两个与点无关的正数是
$$
           D=\mathbb E d_i^2=1/H_4,\qquad
           P=\mathbb E |p_i|^2=H_2/H_4.
$$
于是
$$
     \langle C_{ij}\rangle=\frac{\mathbb E d_i L(i,j)}D,
    \qquad
     \frac{\langle |S|^2 C_{ij}\rangle}{H_2}
                 =\frac{\mathbb E p_i\cdot p_j}P .                 \tag{2}
$$

证明用[各阶同号荷矩阵 (1)](../inequality/frame.md#结论)的同一份二阶矩阵，取
$$
       M_i=\begin{pmatrix}a_i+t_i&u_i\\
                    \overline u_i&a_i-t_i\end{pmatrix},
               \qquad b_i=(t_i,u_i).
$$
四元数足以处理所有 $N\ge3$，此时 $k=5$。复数可用于 $N\ge4$，实数可用于 $N\ge6$，分别给 $k=3,2$。半正定与总和一给表的约束。行列式的极化正是 $L$。对 $z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2$ 有
$$
   \mathbb E L(f,g)L(u,w)
       =\frac{\langle z_f z_g\bar z_u\bar z_w\rangle}
                     {\langle |z_{\mathbf1}|^4\rangle}.
$$
整体平均转动后右侧为
$$
  \frac{N\langle (s_f\cdot s_u)(s_g\cdot s_w)
                    +(s_f\cdot s_w)(s_g\cdot s_u)\rangle
            -2\langle(s_f\cdot s_g)(s_u\cdot s_w)\rangle}
       {2(N-1) H_4}.
$$
可先按 $f=g,u=w$ 对均匀正交标架取二、四阶矩，再极化。对三种配对解这个线性方程给 (1)。取其中两列都为同一单位列或都为全一列就得 (2)。

## 变温只比较两份局部梯度

每边以 $\Delta_e$ 表示两端的差，任取方向。各普通边强度均为 $\beta$。令
$$
  \begin{aligned}
     A&=\frac{N-1}{2N D}\mathbb E\sum_e(\Delta_e d)^2
        +\frac1{4D}\mathbb E\sum_e
               \left[(\Delta_e a)^2-|\Delta_e b|^2\right]^2,\\
     B&=\frac1P\mathbb E\sum_e
                  \left[(\Delta_e a)^2+\tau|\Delta_e b|^2\right].
  \end{aligned}
$$
有确切等式
$$
              \boxed{\quad 2\partial_\beta\log H_2=A-B .\quad}    \tag{3}
$$
其中 $B$ 直接由 (2) 第二式读出带权的 $\sum_e |\Delta_e s|^2$。对 $A$，取 $i,j$ 为一边两端，(1) 或其证明分别给
$$
 \begin{aligned}
     \frac1D\mathbb E(d_i-d_j)^2
               &=\frac{2N}{N-1}\langle 1-C_{ij}^2\rangle,\\
     \frac1D\mathbb E\left[(a_i-a_j)^2-|b_i-b_j|^2\right]^2
               &=4\langle (1-C_{ij})^2\rangle .
 \end{aligned}
$$
所以 $A$ 恰是不带权的同一能量，得到 (3)。两份只用标量场及向量场的同一步差，无需先数总磁矩的各个角向分量。

在三维周期立方体上，若分支有有限右端 $b$，分支内取 $u$，则必有
$$
        \lim_{v\uparrow b}\lim_{L\to\infty}
                    \int_u^v(B-A)\,d\beta=+\infty .                \tag{4}
$$
确实先用 (3) 直接积分，再用[全盒球面极限](../../../ising-to-o-n/work/phase-diagram/loop.md)，$H_2/V^2\to m_*^2$，内部两端均正，故内极限为 $4\log(m_*(u)/m_*(v))$。这一步没有对周期导数的收敛或余项速度作要求。只需要在这种积分次序下控制两个梯度商的超额。两者分别为体量，不能对各自只用常数倍估计。

## 三种分量数上的方差分解

当 $N=3,4,6$，分别取四元、复、实矩阵，则 $k=1/\tau$。对实对称矩阵 $T$ 采用分块
$$
        T=\begin{pmatrix} h_T&x_T^{\mathsf T}\\x_T&Y_T\end{pmatrix},
       \qquad
         Y_T^0=Y_T-\frac{\operatorname{tr}Y_T}{k}I_k,\quad
         r_T=h_T+\frac{\operatorname{tr}Y_T}{k}.
$$
令
$$
        U=\frac1V\sum_i v_i v_i^{\mathsf T},\qquad
        W=\sum_e(\Delta_e v)(\Delta_e v)^{\mathsf T},\qquad
        \xi=\sum_e |\Delta_e s|^2.
$$
定义双线性式
$$
      \mathcal B(T,R)= r_T r_R+
             (1+\tau)\left(\operatorname{tr}(Y_T^0Y_R^0)
                                      -2x_T\cdot x_R\right).
$$
由 (1) 对各个实列取两次相同的配对可知
$$
   D=\mathbb E\mathcal B(U,U),\quad
   D\langle \xi\rangle=\mathbb E\mathcal B(W,U),\quad
   P=\mathbb E r_U,\quad PB=\mathbb E r_W .
$$
这里使用 $\mathcal B(v_f v_f^{\mathsf T},v_g v_g^{\mathsf T})
=(1+\tau)L(f,g)^2-\tau L(f,f)L(g,g)$。把 $b_i$ 同时按独立均匀正交变换旋转，不改任何上述读数，且可设 $\mathbb E x_T=0,\mathbb E Y_T^0=0$，$T=U,W$。于是令 $\widetilde T=T-\mathbb E T$，
$$
 \boxed{\begin{aligned}
     D-P^2&=\mathbb E\mathcal B(\widetilde U,\widetilde U)
               =\frac{\operatorname{Var}(|S|^2)}{H_4^2},\\
       D(A-B)&=\mathbb E\mathcal B(\widetilde W-B\widetilde U,
                                                        \widetilde U).
 \end{aligned}}                                                     \tag{5}
$$
(5) 在均值外把不定号留在一个标量、一个无迹对称矩阵和一个实向量的相关中。即使首式非负，也不能对第二式作普通正内积的推断。这里仍未控制 (4)。
