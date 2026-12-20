# 实际端角响应的正二次变分式

设 $s_i=(T_i,Y_i,Z_i,U_i)$ 为有限连通图上的单位 $N$ 分量自旋，$N\ge3$，$U_i\in\mathbb R^{N-3}$，先验独立均匀，作用为
$$
       \sum_{i<j}J_{ij}s_i\cdot s_j+\sum_i (h_i T_i+u_i\cdot U_i),\qquad
                        J_{ij}\ge0,\qquad h_i\ge0 .
$$
$u_i$ 是任意实向量，连通性只计正强度的边。令 $K_{ij}=\mathbb E Y_iY_j$。给各点取任意实数 $\lambda_i$，目标量为
$$
   \Gamma=\tfrac12\sum_{ij}h_i h_j K_{ij}(\lambda_i-\lambda_j)^2 .
$$
当 $h=b(L+R)$ 而 $\lambda$ 在不交的两端分别为零和一时，$\Gamma=b^2L^{\mathsf T}KR$。以下给出它在任意有限图上的精确变分式，形式只用 $Z$ 的边缘律及给定 $Z$ 后的 $N-1$ 分量模型。它加强了[后验势的二次界](steer.md)，额外保留势的全部二阶导数，并有直接的椭圆证明。

## 四个非负量

记 $Z$ 的边缘密度为 $p$，相对独立均匀球面高度变量的乘积律归一，故对 Lebesgue 测度的密度为
$$
        \rho(z)=p(z)\prod_i c_N(1-z_i^2)^{(N-3)/2}.
$$
置
$$
  m_i=\mathbb E(T_i\mid Z),\quad
  M_{ij}=\mathbb E(T_iT_j-Y_iY_j\mid Z),\quad
  D=mm^{\mathsf T}-M .
$$
条件于 $Z=z$ 是各点半径 $\sqrt{1-z_i^2}$ 的球面图。由[四项式 (1)](balance.md#实场与记录)及[同号荷的逐项符号](../center-plane/charge.md#全图的二阶符号)，有 $0\le m_i\le1,\ 0\le M_{ij}\le m_i m_j,\ D\succeq0$。不要求 $M$ 在矩阵序下半正定。$p,m,M$ 在闭立方体上光滑，$p$ 有严格正下界。这是因为在每点先积分剩余球面方向，半径只按偶次幂出现，各阶导数在紧集绝对收敛。特别
$$
         m_i=(1-z_i^2)a_i(z),\qquad
         h_i>0\ \Longrightarrow\ \inf a_i>0.                          \tag{1}
$$
下界只须先给定 $U$ 后在带一枚平面荷的分子里保留本点一枚反号场腿。再作 $U$ 积分时，除去半径的平方后，平面投影半径的平方对单位球面的平均为 $2/(N-1)$，其余坐标的作用有统一正下界，分母在固定图上有界。若有一处场严格正，则对所有 $i$，$a_i$ 在开立方体内处处严格正，因可用连到正场的任一条路。

以 $\partial_i=\partial/\partial z_i$。对取实值的任意光滑向量函数 $w=(w_i(z))$，定义
$$
 \begin{aligned}
 c_i(w)&=\sum_j J_{ij}(w_i-w_j) z_j,\qquad g_i(w)=\partial_i w_i+c_i(w),\\
 G&=\sum_i h_i\lambda_i z_i,\qquad
 R(w)=\sum_i h_i(\lambda_i-w_i)z_i+m^{\mathsf T}g(w),\\
 \mathcal E(w)
    &=\mathbb E\bigg[\sum_i h_i m_i(\lambda_i-w_i)^2
          +\sum_{i<j}J_{ij}M_{ij}(w_i-w_j)^2\\
    &\hspace{24mm}+\sum_{ij}M_{ij}|\partial_i w_j|^2
                       +g(w)^{\mathsf T}Dg(w)\bigg].
 \end{aligned}
$$
函数只需在闭立方体上光滑，第三项的 $i,j$ 包含同点、相邻点及任意远的点。则
$$
 \boxed{\qquad
    \mathcal E(w)=\Gamma+\mathbb E R(w)^2+
      \tfrac12\mathbb E\sum_{ij}M_{ij}(\partial_i w_j-\partial_j w_i)^2 .
       \qquad}                                                       \tag{2}
$$
并且
$$
 \boxed{\qquad
 \Gamma=\inf_w\mathcal E(w)=\inf_\psi\mathcal E(\nabla\psi).
         \qquad}                                                      \tag{3}
$$
右端的梯度是关于 $z$ 的普通梯度。所有场点均严格正时，后一极小值达到，所给解同时有 $R(w)=0$。对无场点，不要求在退化的立方体边界先有光滑解。

## 依赖自旋的局部换元

在 $Y,Z$ 平面，以角度 $\delta w_i(z)$ 将第 $i$ 个自旋换成
$$
    (Y_i\cos(\delta w_i)-Z_i\sin(\delta w_i),\
      Y_i\sin(\delta w_i)+Z_i\cos(\delta w_i)).
$$
对固定光滑 $w$ 和充分小的 $|\delta|$，这是全乘积球面的微分同胚。例如给定像，逆像要求先确定每点的旧 $Z_i$，将上式按给定角度逆旋转所得的 $Z$ 坐标看作旧 $z$ 的函数。它将闭立方体映入自身且 Lipschitz 常数为 $O_w(|\delta|)$，故逆像唯一并光滑。微分先去掉每点正交转动后，在原切空间内得到恒等加上
$$
     v\longmapsto
       \left(\delta\,A s_i\sum_j \partial_j w_i\,v_{j,Z}\right)_i ,
       \qquad (A s_i)_Y=-Z_i,\quad (A s_i)_Z=Y_i .
$$
由 $\det(I+BC)=\det(I+CB)$，相对球面体积的 Jacobian 为
$$
             \det\big(I+\delta\,\operatorname{diag}(Y)\nabla w\big),
       \qquad(\nabla w)_{ij}=\partial_j w_i .
$$
因而换元后的对数密度在零处的一、二阶导数分别为
$$
  \begin{aligned}
 A_1&=g(w)\cdot Y,\\
 A_2&=-\sum_{i<j}J_{ij}(w_i-w_j)^2(Y_iY_j+Z_iZ_j)
                  -\sum_{ij}Y_iY_j\,\partial_i w_j\partial_j w_i .
 \end{aligned}                                                       \tag{4}
$$
第二式末项是 Jacobian 的贡献。

考察 $F_\delta=\sum_i h_i[\cos(\delta\lambda_i)Y_i+
\sin(\delta\lambda_i) Z_i]$。不换元时 $Y,Z$ 的共同旋转给
$$
              \mathbb E F_\delta^2=h^{\mathsf T}K h-\delta^2\Gamma
                                                    +O(\delta^4).
$$
换元时要将 $F_\delta$ 中的 $\lambda_i$ 改成 $\lambda_i-w_i$，故记
$$
      F_0=h\cdot Y,\qquad q=\sum_i h_i(\lambda_i-w_i)Z_i ,
$$
则二次系数是
$$
 \mathbb E\left[
       q^2-F_0\sum_i h_i(\lambda_i-w_i)^2 Y_i
       +2q F_0 A_1+\tfrac12 F_0^2(A_1^2+A_2)\right].                \tag{5}
$$

在原图用整体转动 $\mathcal R Y_i=T_i,\ \mathcal R T_i=-Y_i,\ \mathcal R Z_i=0$，有
$$
  \mathbb E(F_0 V\mid Z)=\mathbb E(\mathcal R V\mid Z),\qquad
  \mathbb E F_0^2 V=\mathbb E[(h\cdot T)V]+\mathbb E\mathcal R^2 V .
$$
对 $V=A_1^2+A_2$，第二式右边第一项为零。它是 $\mathbb E(h\cdot T)$ 换元后的二阶导数，因为换元本身不动 $T$。由 (4) 的第二次转动得到
$$
 \begin{aligned}
 \tfrac12\mathbb E\mathcal R^2 V
     =\mathbb E\bigg[g(w)^{\mathsf T}M g(w)
          -\sum_{i<j}J_{ij} M_{ij}(w_i-w_j)^2
          -\sum_{ij}M_{ij}\,\partial_i w_j\partial_j w_i\bigg].
 \end{aligned}
$$
(5) 前三项的期望为 $\mathbb E[q^2-\sum_i h_i m_i(\lambda_i-w_i)^2+
2q\,m^{\mathsf T}g(w)]$。代入并令 (5) 等于 $-\Gamma$，用
$$
       q^2+2q\,m^{\mathsf T}g+g^{\mathsf T}Mg
                              =R(w)^2-g^{\mathsf T}Dg
$$
及 $M$ 的对称性即得 (2)。

## 逼近极小值

只在点 $i$ 作 $T_i,Z_i$ 分部积分，以 $\mathcal R_i Z_i=T_i$。对只依赖 $Z$ 的测试得到
$$
      \rho^{-1}\partial_i(\rho m_i)
         =-h_i z_i+\sum_j J_{ij}(m_i z_j-m_j z_i).
$$
于是
$$
 R(w)=G+\rho^{-1}\sum_i\partial_i(\rho m_i w_i),\qquad
 R(\nabla\psi)=G-\mathscr L\psi,\qquad
 \mathscr L=-\rho^{-1}\sum_i\partial_i(\rho m_i\partial_i).
                                                                    \tag{6}
$$
若所有 $h_i=0$，取 $w=0$ 即可。以下至少有一处严格正。$G$ 是均值零的读数。只要证明 $\mathscr L$ 在光滑函数上的像于 $L^2(\rho\,dz)$ 的均值零子空间稠密，再取 $\mathscr L\psi_n\to G$，(2) 中梯度的反对称项为零，即得 (3)。

把每个 $z_i$ 看作一个辅助 $S^{N-1}$ 的高度。对乘积均匀概率用算子
$$
       A=-\sum_{i,b}D_{i,b}\big(p a_i D_{i,b}\big),
$$
其中 $D_{i,b}$ 遍历第 $i$ 个球面的全部坐标平面转动生成元。作用在只读高度的函数上，$A=p\mathscr L$，因为高度的球面梯度平方为 $1-z_i^2$。当各场严格正时，由 (1) 这是紧流形上光滑、对称且一致椭圆的算子。取 $A\psi=pG$ 的均值零解即得光滑极小元。解自动在各自保高度的正交群下不变，故为闭立方体上的光滑高度函数。在极点附近可在切平面坐标上沿一根直径限制，光滑偶函数是半径平方的光滑函数，各点依次如此。

在有零场点时，对任意在 $L^2(\rho\,dz)$ 中垂直于上述像的函数 $v$，将其提升到辅助球面乘积上，得 $A v=0$ 的分布解。确实任取光滑测试可先按每点保高度的正交群平均，$A$ 与平均交换，$v$ 不变。下面证明 $v$ 必为常数，这也绕开了立方体边界处系数退化的问题。

记 $P_k$ 为各点球谐次数之和等于 $k$ 的正交投影。每个 $D_{i,b}$ 与 $P_k$ 交换，在其像上范数至多 $C(k+1)$。任意光滑乘子 $d$ 满足
$$
           \|P_k d P_l\|\le C_{d,M}(1+|k-l|)^{-M}
                                      \quad\text{对任意 }M>0 .
$$
因为球谐展开中总次数小于 $|k-l|$ 的部分对此块无贡献，其余部分的一致范数任意幂衰减，后者由对光滑函数反复作用乘积 Laplace 算子及 Sobolev 嵌入即得。取光滑实截断 $\chi$ 在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零，令 $S_r=\sum_k\chi(k/r)P_k$。双重交换子 $[S_r,[S_r,A]]$ 的 $k,l$ 块为
$$
           (\chi(k/r)-\chi(l/r))^2 P_k A P_l .
$$
非零时 $\min(k,l)\le 2r$，由 Lipschitz 性，前因子乘 $(k+1)(l+1)$ 至多为 $C(1+|k-l|)^2$，这里 $r\ge1$。对乘子 $p a_i$ 用上式及分块 Schur 界，交换子在 $L^2$ 上一致有界，并强收敛到零，因在每个固定次数的向量上可逐块支配收敛。因此
$$
    \langle S_r v,A S_r v\rangle
         =-\tfrac12\langle v,[S_r,[S_r,A]]v\rangle\longrightarrow0 .
$$
等号用了 $Av=0$ 的分布意义及 $S_r$ 的光滑有限秩像。每点各自去掉两极后，所有 $p a_i$ 在任意内紧集有严格正下界。$S_r v$ 趋于 $v$，所以 $v$ 在该连通开集上分布梯度为零，必为常数。两极的原像零测，证毕。

## 一阶式及闭包

对任何光滑 $w$，给 $F_\delta$ 及 $T_i F_\delta$ 分别乘上光滑的 $\phi(Z)$，比较换元前后的一阶项，得到
$$
 \begin{aligned}
   \mathbb E[G\phi]
      &=\mathbb E[R(w)\phi]+\mathbb E\sum_j m_j w_j\partial_j\phi,\\
   \mathbb E[(m_iG+(Dg(w))_i)\phi]
      &=\mathbb E[m_iR(w)\phi]+\mathbb E\sum_j M_{ij}w_j\partial_j\phi .
 \end{aligned}                                                        \tag{7}
$$
这里换元后 $\phi$ 的导数是 $\sum_j w_j Y_j\partial_j\phi$，由 $T,Y$ 分部积分有
$\mathbb E[T_i F_0 Y_j\mid Z]=M_{ij}$。

令 $w^{(n)}=\nabla\psi_n$ 为上节所得。把 (2) 用在两项之差上并取 $\lambda=0$，知能量中四个平方项对应的加权向量在 $L^2$ 中都是 Cauchy 列。在开立方体的内紧集，$M_{ij}$ 有严格正下界，因为带两枚同号荷可各走一条通往场的路。由连通性，$w^{(n)}$ 局部强收敛于某 $w$，一阶偏导也局部强收敛于相应弱偏导。因此极限中的四个量仍取定义中的形式，$\mathcal E(w)=\Gamma$，$R(w)=0$ 几乎处处，且 $\partial_i w_j=\partial_j w_i$。这给出能量闭包中的极小元。

(7) 也可传给该极限。具体地，[沿路控制 (4)](steer.md#两个严格性事实) 在此仍有
$$
 \sum_i m_i^2 v_i^2\le C\left(\sum_i h_i m_i v_i^2
              +\sum_{i<j}J_{ij}M_{ij}(v_i-v_j)^2\right).
$$
先给定 $U$ 作相同的路展开，再对 $U$ 积分。于是 $m_i$ 与从 $i$ 到正场的简单路上 $\prod_{j\in\pi}(1-z_j^2)$ 的最大值双向可比，$M_{ij}\ge c m_i m_j$。下界中每个方向的平面半径平方或四次方的均值是严格正的固定数。上界取出两维平面半径因子后只需用剩余半径至多一。常数均可依赖这张有限图及场。由此 $m_j w_j^{(n)}$ 在 $L^2$ 收敛，$M_{ij}\le m_i m_j$，$D$ 有界，故 (7) 在极限成立。

## 柱上的含义

在[两端同向的柱](../infrared/hodge.md#两个不同平面的整体旋转)，两端方向取 $a e_X+b e_T$，中段有沿 $X$ 的场。$X$ 归入 $U$ 块，$h=b(L+R)$，取 $\lambda$ 为右端的示性函数，则 $\Gamma=b^2\gamma$。无需再固定其余分量，就可用 (2) 及 (3)。

对只在中段变化、斜率 $O(1/n)$、两端值分别为零和一的确定函数 $f$，令 $w=f$，第一、三项为零，第二项因 $M_{ij}\le m_i$，在显著传输样本上是 $o(\gamma)$。尚未证明第四项 $\mathbb E[c(f)^{\mathsf T}D c(f)]$ 也有这一量级。允许 $w$ 依赖高度时，$\partial_i w_i$ 可以与 $c_i(w)$ 抵消，同时须控制 $M$ 加权的全部一阶导数。变分式本身没有给出这种试验函数。
