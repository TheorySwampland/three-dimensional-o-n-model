# 自适应二阶响应必须在许多方向上增长

**研究推导，待复核。** 在[自适应振幅报告](adaptive.md)中多加三次读数和实场的费用，使每一时刻径向响应导数的算子范数受控。于是在 W 下有一段越来越短的时间，去掉越来越多的最大奇异值以后，该导数平方和的积分仍有正下界。读数无需截断，起点同时有[独立普通桥的平方和上界](initial.md#初始能量有界)。

## 有限图设置

采用[两块投影](projection.md)的零场 $F,G,D,L,H,r_i,w_i$，限于 $N=3,4$。沿图列假设
$$
               L\ge \ell>0,\qquad D\longrightarrow0,\qquad
                      \mathbb E H^4\le C .
$$
两磁窗读数 $F,G$ 的四阶矩一致有界，由同轴磁八阶矩上界。在[初始能量](initial.md#初始能量有界)的快纪录应用时，对 $H$ 使用[二荷矩 (1)](../../large-charge/tensorhardy.md#结论)即可。

写 $U=F-G,\ V=F+G,\ S=V+H$。用[振幅报告 (1)](adaptive.md#振幅和旋转)的 $c_i,\kappa_{ij},C_{ij}$。取
$$
     P_X=\mathbb E[e^{X_f}\mid a],\qquad
     P_Y=\mathbb E[e^{Y_f}\mid a],\qquad
     K=\mathbb E_t[(P_X+P_Y)(q-\widehat q)(q-\widehat q)^{\mathsf T}].
$$
下面将证 $K$ 逐项非负。取
$$
 \begin{aligned}
     v_i&=w_i/r_i+c_i^S,\qquad
     \gamma_i=w_i/v_i,\qquad
     \lambda_i=\frac{w_i}{v_i+c_i^{H^3}+\widehat B_i+(Kw)_i},\\
     u_i&=c_i^U/v_i,\qquad
     A=\sum_i w_i(c_i^U)^2/v_i,\qquad
     \mathcal R=\sqrt\gamma\left(\kappa^U-\operatorname{diag}(u_i)\kappa^S\right)
                                                   \sqrt\lambda .
 \end{aligned}                                                       \tag{1}
$$
精度采用 $\lambda$，$\widehat B$ 取[旋转系数](adaptive.md#振幅和旋转)的后验均值或零。精度向量夹在矩阵外面时表示对角矩阵。令 $T\to0$ 且 $D/T\to0$。存在 $c>0$，使对每个整数 $k\ge0$ 满足 $kT\to0$，
$$
 \boxed{\quad
    \liminf\mathbb P\left\{
         \int_0^T\sum_{j>k}\sigma_j(\mathcal R(s))^2\,ds>c
                         \right\}\ge c .
      \quad}                                                       \tag{2}
$$
奇异值按不增排列，故允许每个时刻依实际记录重新选取要删去的方向。也可取 $T=C_*D$ 及 $k\le c_*/T$，分别用足够大的 $C_*$ 和足够小的 $c_*$。

## 对每个后验的算子界

我们证明
$$
      \|\mathcal R\|_{\rm op}
          \le C'(1+|\widehat F|+|\widehat G|+|\widehat H|).           \tag{3}
$$
先看 $K$ 中 $P_X$ 的一项。将当前后验乘 $P_X$ 归一，仍有振幅格条件，因为是在第一块加非负同向场，见[两种极端边界](../twoplane/quiet.md#一处振幅的两种极端边界)。故新协方差矩阵逐项非负。$P_X$ 递增，均值改变量的每个分量均非负，故用旧均值中心化的二阶矩只多一个逐项非负矩阵。$P_Y$ 同理，均值改变量全非正。由此 $K$ 逐项非负。

因为 $Cw=c^H\le v$，矩阵 $\sqrt\gamma C\sqrt\gamma$ 由正向量检验是压缩，$\lambda\le\gamma$。同样 $\sqrt\lambda K\sqrt\lambda$ 是压缩。给定振幅后的轴向分布对称，故由四阶项和 Jensen 有 $F^2\le24d^2 P_X,\ G^2\le24e^2 P_Y$。因此对单位向量 $b,b'$，
$$
  \left|\mathbb E_t\left[
        F\,b^{\mathsf T}\sqrt\gamma(q-\widehat q)
         (q-\widehat q)^{\mathsf T}\sqrt\lambda b'\right]\right|
      \le \sqrt{24}\,d
$$
由 Cauchy 将 $F$ 放在 $\lambda$ 一侧。于是 $\|\sqrt\gamma\kappa^F\sqrt\lambda\|_{\rm op}\le\sqrt{24}\,d+|\widehat F|$，$G$ 同理。

还须处理 $\kappa^H$。固定当前后验，撇号表示独立副本，$\delta q=q-q'$，$\delta H=H-H'$。考虑
$$
  B_*=\tfrac12\mathbb E_t[(H+H')^2\,\delta q\,\delta q^{\mathsf T}].
$$
给定每个格点两副本的无序对，保留交换它们的符号。条件符号律在整体反号下不变且满足格条件。确实原振幅密度在两份副本上相乘，第一份关于符号递增取值，第二份关于符号递减取值，两因子的格条件均保留。并列值可加独立公平符号。故条件下 $\mathbb E[\delta q_i\delta q_j]\ge0$，且 $\mathbb E[\delta q_i(\delta H)^3]\ge0$，因为两因子都是奇的递增函数。同时 $H+H'$ 固定。由
$$
           H^3-(H')^3=\tfrac34(H+H')^2\delta H+\tfrac14(\delta H)^3
$$
得 $B_*$ 逐项非负，且 $B_* w\le(4/3)c^{H^3}$。于是 $\sqrt\lambda B_*\sqrt\lambda$ 的算子范数至多 $4/3$。

最后由
$$
       \kappa^H=\tfrac12\mathbb E_t[
              (H+H'-2\widehat H)\,\delta q\,\delta q^{\mathsf T}]
$$
对两个向量作 Cauchy，把 $H+H'$ 放在 $\lambda$ 一侧，另一侧只用 $\sqrt\gamma C\sqrt\gamma$。结合 $|u_i|\le1$ 即得 (3)。

## 费用与方差

各 $c_i^{H^3}$ 的均值不增，因为 $H^3$ 递增。故在本试验中
$$
   \mathbb E\sum_i w_i^2/\lambda_i\le C_1,\qquad
   \mathbb E\sum_i\lambda_i\widehat B_i^2\le C_1,
            \qquad \mathbb E A^2\le C_1.
$$
第一项多付 $\mathbb E H^4$ 和 $\mathbb E[w^{\mathsf T}K w]=\mathbb E[(P_X+P_Y)(H-\widehat H)^2]$，用 Cauchy、同轴实指数矩及 $H$ 四阶矩即可。最后一项因
$A\le\sum_i w_i c_i^S=\operatorname{Cov}_t(S,H)$，再用条件 Jensen 和四阶矩。

由[同一振幅报告 (3)](adaptive.md#精度和三项预算)，
$$
      \mathbb E\sum_i w_i c_i^V(s)\ge 2\ell-s,\qquad
      \int_0^T\mathbb E\sum_i \lambda_i c_i^{F}c_i^{G}\,ds\le D .
$$
取 $T$ 充分小，由 Cauchy 和 $(c_i^V)^2=(c_i^U)^2+4c_i^{F}c_i^{G}$ 得
$$
      \frac1T\int_0^T \mathbb E A(s)\,ds
              \ge \ell^2/C_1-4D/T .
$$
用了 $\lambda_i\le\gamma_i$。所以存在确定时刻 $t\le T$ 有 $\mathbb E A(t)\ge c_1>0$。

## 停止和删去大奇异值

令 $\tau$ 为 $\int_0^s\|\mathcal R\|_{\rm HS}^2 du$ 首达 $\epsilon$ 的时刻。在 (1) 的 $v_i$ 中不含 $\widehat B_i$，故完全沿[径向能量 (4)](adaptive.md#径向响应的能量)的 Itô 计算，二阶项就是 $\|\mathcal R\|_{\rm HS}^2$，其余漂移至多 $3A$。因此
$$
     \mathbb E A(t\wedge\tau)\le e^{3T}\epsilon,\qquad
     c_1\le e^{3T}\epsilon+\sqrt{C_1\mathbb P(\tau\le T)} .
$$
此处 $A(0)=0$ 用了径向读数在每个 $q_i$ 上的投影为零。取小固定 $\epsilon$，得到 $\mathbb P(\tau\le T)$ 的正下界。由 (3)，任意删去的前 $k$ 项积分期望至多 $C' kT$，因为各后验均值二矩有界。用 Markov 即得 (2)。

在起点，$\mathcal R(0)=\sqrt{\gamma(0)}\,\kappa^U(0)\sqrt{\lambda(0)}$，由[二访上界](initial.md#初始能量有界)在带空带的快纪录上 Hilbert–Schmidt 范数有界。尚未证明上述大量方向的二阶信息在正时间内无法生成。

## 先删去短距对

(2) 中允许先把逐时依历史任取的一组位置 $E_s$ 上的矩阵元置零，只需
$$
         \int_0^T\sum_{(i,j)\in E_s}w_iw_j\,ds\longrightarrow0
                                    \quad\text{依概率}.                \tag{4}
$$
事实上，对任意递增读数 $P$，
$$
                   |\kappa_{ij}^P|
                         \le\min(c_i^P,c_j^P).
$$
为证此式，将后验按单点权 $a_j$ 与 $1-a_j$ 拆成两个归一后验的混合。两后验对 $P,q_i$ 的协方差非负，且两者的均值在第一份中都较高。因此
$$
  0\le\mathbb E_t[(P-\widehat P)(q_i-\widehat q_i)a_j]\le c_i^P.
$$
减去 $\widehat a_j c_i^P$ 即得所称估计，交换 $i,j$ 同理。

于是 $|\kappa^U_{ij}|,|\kappa^S_{ij}|\le \min(v_i,v_j)$，有
$$
           |\mathcal R_{ij}|^2\le 4 w_iw_j .
$$
由 (4)，删去项在时间积分下的平方范数依概率趋零。而去掉最大 $k$ 个奇异值后的剩余范数正是到秩至多 $k$ 矩阵集合的 Frobenius 距离，关于输入为一阶 Lipschitz。用时间 $L^2$ 三角不等式即可。

例如在实心盒的恒定 $w_i\asymp (R^3 b_R)^{-1}$ 情形，每行任删 $o(Y_R/T)$ 个位置都合格。特别可将距离 $l$ 内的各对全删，只须 $T(1+l)^3=o(Y_R)$。此处也可以在删短距后重新选择奇异方向。
