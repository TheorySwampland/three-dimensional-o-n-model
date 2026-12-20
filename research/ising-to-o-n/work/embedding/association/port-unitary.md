# 任意平移态的球谐边代价

取[球面外反射](port-shift.md)中的模型，$N\ge2$，$d\ge1$。允许任意平移不变的连续单点势 $U$，以 $\mu$ 记任意平移不变 Gibbs 态，也允许采用有限偶周期格的 Gibbs 律。用实球面 $L^2$ 内积。以下为研究推导，待独立复核。

## 局部代价

沿用[反射正性的球谐代价](port-rp.md)中的核
$$
 T(s,t)=e^{\beta s\cdot t},\quad
 F_a(s)=s^a,\quad Q_a=[F_a,T],\quad R_a=[F_a,Q_a],
       \quad D^{(a)}=(Q_aT^{-1/2})(Q_aT^{-1/2})^*,
$$
其中 $F_a$ 作为算子时表示乘法。对任意有限支撑实边函数 $h$，有
$$
 \boxed{\quad
    \mu\left[\left(\sum_{e=xy}h_e(s_x^a-s_y^a)\right)^2\right]
      \le \sum_{e=xy} h_e^2\, b_{a,e},\qquad
    b_{a,e}=\mu\left[\frac{(R_a+D^{(a)})(s_x,s_y)}
                            {T(s_x,s_y)}\right].
 \quad}                                                               \tag{1}
$$
核相除均为点态比。对每条边，
$$
                   \sum_a b_{a,e}\le 1/r-r,
           \qquad r=r_N(\beta).                                       \tag{2}
$$
这里 $r_N$ 是 $N$ 分量的单边点积均值。结论不要求 $\mu$ 在自旋空间旋转不变。特别，对 $d\ge3$ 的无限格和任意有限支撑实源 $f$，有
$$
     \boxed{\qquad
       \mu\left[\left|\sum_x f_x(s_x-m)\right|^2\right]
             \le (1/r-r)\langle f,L^{-1} f\rangle,
     \qquad}                                                          \tag{3}
$$
其中 $m$ 为平移不变信息下的条件均值，$L$ 为每条边权一的正 Laplace 算子。各轴有不同边强度时，同样可用边权 $r_e/(1-r_e^2)$ 的 Laplace 算子并去掉 (3) 右侧的前因子。

## 正交转动

令 $P_n$ 为到前 $n$ 次球谐（含零次和第 $n$ 次）的正交投影。在这个有限维子空间上取实反自伴矩阵
$$
               K_n=T^{-1/2}P_n Q_a P_n T^{-1/2},
$$
在正交补上置零。则
$$
               T_v^{(n)}=T^{1/2}\exp(vK_n)T^{1/2}
$$
给出[正交核插入](port-shift.md#可插入的正交核)允许的核。确实，$T^{1/2}(s,\cdot)$ 与 $\Phi(s)$ 在单位球面上的 Gram 核相同，故两者的闭张成之间有实等距同构。前者的闭张成为整个球面 $L^2$，由 $T$ 各球谐特征值严格正得出。将 $\exp(v K_n)$ 搬到后者的闭张成，在余下空间用恒等即可。固定 $n$ 时核连续，$v$ 充分小则严格正。

在所有边上取 $v=\lambda h_e$，以 $T_v^{(n)}/T$ 的乘积作插入。由所引不等式，其平均在 $\lambda=0$ 有最大值一。各核的一阶导为 $Q_{a,n}=P_nQ_aP_n$，二阶导为 $-D_{a,n}$，其中
$$
            D_{a,n}=(P_n Q_a P_n T^{-1/2})(P_n Q_a P_n T^{-1/2})^* .
$$
对乘积取二阶导得
$$
   \mu\left[\left(\sum_e h_e Q_{a,n}/T\right)^2\right]
        \le \sum_e h_e^2\mu\left[(Q_{a,n}/T)^2+D_{a,n}/T\right],
$$
每个比值在相应边上计算。由[核的一致收敛](port-rp.md#核的收敛)可送 $n\to\infty$。此时 $Q_a/T=s^a-t^a$，$(Q_a/T)^2=R_a/T$，证明 (1)。

## 逐个球谐次数的比较

写 $t_l$ 为 $T$ 在 $l$ 次球谐空间的特征值，$\Pi_l$ 为相应投影。对固定边 $e=xy$ 置
$$
                  p_l=t_l\,\mu\left[\frac{\Pi_l(s_x,s_y)}
                                             {T(s_x,s_y)}\right].
$$
则 $p_l\ge0$，且 $\sum_l p_l=1$。后者由 $T=\sum t_l\Pi_l$ 的一致收敛。前者也可从正交核插入直接看出。对单条边使用在第 $l$ 次球谐上翻转符号的正交变换，得核 $T-2t_l\Pi_l$。偶周期上其插入平均至多一。取原核与此核的凸组合 $T-u t_l\Pi_l$，$0<u<2$，并对任意多条边作相同组合，分别展开就有相同上界。对充分小的 $u$ 核为正，从而稀疏平移的转移证明也适用于无限态。这与[任意态删去一条切边的正性](../../continuity/plane.md#半整面的两种扰动)一致。

令 $r_l^*=t_{l+1}/t_l$，$D_l=1/r_l^*-r_l^*$，使用[球谐转移](port-cycle.md#球谐转移)的维数 $d_l=c_l+c_{l-1}$。对所有分量求和，算子
$\sum_a(R_a+D^{(a)})$ 在自旋空间旋转下不变，在每次球谐上为标量。也可直接将每项写成相邻两次投影之间的坐标乘法之和，由球面加法公式所得的核仅依赖 $s\cdot t$。按[边代价的迹计算](port-rp.md#计算边代价)，第 $l$ 次的标量为 $t_l A_l$，其中
$$
            A_l=\frac{c_lD_l-c_{l-1}D_{l-1}}{d_l},
          \qquad c_{-1} D_{-1}=0 .
$$
因而有精确式
$$
                      \sum_a b_{a,e}=\sum_{l\ge0} p_l A_l .             \tag{4}
$$
这里不用假设 $\mu$ 的两点边缘是径向的。

记 $\alpha_l=(N+2l-1)/(N-1)$。由[不同维数的比值](port-rp.md#不同维数的比值)，$D_l/\alpha_l$ 严格递减。用 $c_l\alpha_l-c_{l-1}\alpha_{l-1}=d_l$，得到
$$
   A_l\le\frac{D_l}{\alpha_l}\le D_0=1/r-r .
$$
所以 (2) 成立。还得到了依赖该边二点边缘的改进
$$
           \sum_a b_{a,e}\le D_0-
                      (1-p_0)(D_0-D_1/\alpha_1).
$$
此处 $p_0=t_0\mu(e^{-\beta s_x\cdot s_y})$。最后在 (1) 取 $h_{xy}=v_x-v_y$ 并对坐标求和，再用[一般局部源的逼近](port-shift.md#任意局部源)即可得 (3)。
