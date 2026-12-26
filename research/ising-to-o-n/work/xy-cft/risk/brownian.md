# 真实磁化响应的整条路径只需一个有界首荷测试

**格点推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，假定标准柱曲率一致有界。用[两端互信息的首荷](harmonic.md)及[中间真表](relay.md)的几何与记号。两端真表 $U,V$ 的位置可对换，内盒与外部时取 $\rho=r/R$，两盒时取 $\rho=rs/L^2$，记
$$
                   t=\rho^\gamma,\qquad
                   e_t=t^4\log^2(2/t),\qquad \gamma>1/2 .
$$
下文 $s$ 表报告精度。取 $U$ 上任意有限维有界实向量 $X=X(U)$，维数和幅度可随格距任意改变。用独立标准 Brownian 运动读
$$
          Y_s=sX+W_s,\qquad
          d_s=E_P[X\mid V,Y_s]-E_P[X\mid Y_s],
$$
$P$ 为真实联合律，$Q$ 为先独立抽两端真实边缘再用同一报告核的律。对任一实核 $G$ 记
$$
       b_s(G)=\operatorname{Cov}_Q(X,G(U,V)\mid V,Y_s).
$$
右边先将 $V$ 当成固定参数，预测只需普通的 $U$ 端报告。取以下两种函数的任意一种，
$$
  G(u,v)=2\Re C_{UV}(u,v),\qquad
  G(u,v)=2\Re\int F_z(u)H_z(v)\,d\pi(z).
$$
后一种只用相邻两对的归一首荷，$\pi$ 是中间真格表的原边缘。两种均满足 $\|G\|_\infty\le Ct$。则
$$
   \boxed{\qquad
       E_P\int_0^\infty |d_s-b_s(G)|^2\,ds\le C e_t .
     \qquad}                                                         \tag{1}
$$
这是沿真实样本同时控制整段向量响应。对 $U$ 为外壳、$V$ 为内盒、$X=(s_i/\sqrt{c_a})_{i\in U}$，$d_s$ 正是[单点响应积分](../pressure/response.md)中用到的有号磁化差。这里的误差随几何比而减小，单凭 (1) 没有在某个固定比上证明大精度尾消失。

## 同时选择时间和坐标

任一依赖 $V$ 和报告路径的可测实矩阵 $D_s$，只要算子范数至多一，就有
$$
   \boxed{\quad
     \left|\left(E_P\int |D_s d_s|^2ds\right)^{1/2}
             -\left(E_Q\int |D_s b_s(G)|^2ds\right)^{1/2}\right|
                \le C\sqrt{e_t}.
        \quad}                                                       \tag{2}
$$
两项积分均为从零到无穷。可在知道路径以后选取积分区段和欲保留的各点。若 $X$ 足以恢复 $U$，取 $\sigma$ 为 $V$ 和报告路径的任意停时，便有
$$
  \left|\left(E_P\int_\sigma^\infty |d_s|^2ds\right)^{1/2}
       -\left(E_Q\operatorname{Var}_Q(G\mid V,(Y_s)_{s\le\sigma})
                                    \right)^{1/2}\right|
                                      \le C\sqrt{e_t}.               \tag{3}
$$
特别是 $\sigma$ 为确定时间时，第一项就是 $\sqrt{2 I_P(U:V\mid Y_\sigma)}$，第二项在 $U$ 端给定报告后计算方差，再对**独立**的 $V$ 取平均。若 $X$ 不恢复 $U$，第二项中将 $G$ 换成 $E_Q[G\mid X,V]$ 即可。

## 协方差的二次变差

以下先在有限格表上证明。记 $\mathcal F_s=\sigma(V,Y_u:u\le s)$。在 $Q$ 下，任一有界 $K=K(U,V)$ 的预测 $L_s=E_Q[K\mid\mathcal F_s]$ 满足
$$
           dL_s=b_s(K)\cdot
                         (dY_s-E_Q[X\mid V,Y_s]\,ds).
$$
这是对分子、分母同时使用混合似然
$\exp(X\cdot Y_s-s|X|^2/2)$ 的 Itô 公式，括号是 $Q$ 下的创新 Brownian 运动。全程减去起始值，得
$$
              E_Q\int |b_s(K)|^2ds\le E_Q|K|^2 .
$$
且当 $\|K\|_\infty\le C_0t$ 时，
$$
                     E_Q\exp\left(\frac c{t^2}
                                      \int |b_s(K)|^2ds\right)\le C.
                                                                    \tag{4}
$$
事实上从任意确定时间起，剩余积分的条件期望至多 $C_0^2t^2$。对积分的 $n$ 次幂按时间排序，再由最晚时间往回条件平均，上界为 $n!(C_0^2t^2)^n$。故 (4) 对任意维数和任意向量信号采用同一常数。

## 先用线性密度换掉两端联合律

记 $g=2\Re C_{UV}$，当 $t$ 充分小时置 $L=(1+g)Q$，故 $1/2\le dL/dQ\le3/2$。由[半周商的近似律 (4)](interactive.md#独立预测的剩余部分)和[中间表乘法 (4)](relay.md#中间表上的近似乘法)，
$$
                    D(P\Vert L)\le C e_t,\qquad
                    E_Q|g-G|^2\le C e_t .                           \tag{5}
$$
$L,P,Q$ 的 $U$ 边缘相同，$V$ 边缘也相同。按[真实响应公式 (3)–(4)](../pressure/response.md#比值过程)对 $P,L$ 在 $\mathcal F_s$ 上的似然比取对数，每个有限时段的相对熵是两份条件漂移差平方积分在 $P$ 下期望的一半。由数据处理和单调极限，
$$
    E_P\int |E_P[X\mid V,Y_s]-E_L[X\mid V,Y_s]|^2\,ds
                                                  \le 2D(P\Vert L).
$$
而
$$
  E_L[X\mid V,Y_s]-E_P[X\mid Y_s]
                       =\frac{b_s(g)}{1+E_Q[g\mid V,Y_s]} .
$$

由 (4)，在 $Q,L$ 下 $\int |b_s(g)|^2ds$、$\int|b_s(g-G)|^2ds$ 都有尺度 $Ct^2$ 的指数矩。用[指数矩换测度 (2)](martingale.md#有界预测的平方和)由 $L$ 换到 $P$，均值改动至多 $Ct^2\sqrt{e_t}\le Ce_t$。在 $L$ 下两项均值分别至多 $Ct^2,Ce_t$，由 $L\le(3/2)Q$ 和 (5) 得到。因此抹去分母只付 $Ct^2\cdot Ct^2$ 的平方误差，再将 $g$ 换成 $G$ 只付 $Ce_t$，证得 (1)。其它 $t$ 用 $E_P\int |d_s|^2ds\le2I_P(U:V)\le Ct^2$、(4) 及熵变分，放大常数即可。

对 $Z=\int |D_s b_s(G)|^2ds$，同一指数矩比较给
$$
                  |E_P Z-E_Q Z|\le Ct E_Q Z+Ce_t .
$$
因 $E_Q Z\le Ct^2$，开平方后的两项相差至多 $Ct^2+C\sqrt{e_t}$，与 (1) 合用即得 (2)。在 (2) 中选停后的全坐标，利用 $Y_s/s\to X$ 及给定 $X,V$ 后整条报告与 $U$ 独立，预测鞅的终值为 $E_Q[G\mid X,V]$。由停时后的等距公式得 (3)。

## 大积分的质量

由 (1)、(4)、(5) 还得到任意 $K\ge1$ 的期望尾
$$
        E_P\left(\int_0^\infty |d_s|^2ds-Kt^2\right)_+
                           \le C t^2 e^{-cK}+C e_t .
                                                                    \tag{6}
$$
确实先用 $|d_s|^2\le2|d_s-b_s(G)|^2+2|b_s(G)|^2$，第二项截尾后在 $L$ 下用 (4)，在 $P$ 下只需再付指数矩换测度误差。若 $t$ 在某个固定正下界以上，可用总能量界。本式只给出 $Ce_t$ 量级以内的大水平余项，并未给出任意高水平上的纯指数压制。
