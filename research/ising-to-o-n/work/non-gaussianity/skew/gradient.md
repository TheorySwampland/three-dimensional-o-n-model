# 只读最近邻梯度后的未接场核

**研究推导，待复核。** 采用[去均值报告](report.md)的三维最近邻铁磁单位球面、偶周期磁化率阈值 $\beta=\beta_*$、W 假设和可积二荷牛顿纪录。固定 $3\le N<\infty$，$n=R^3$，$g=g_R$，$b=b_R$，$m=nb$，$b\gtrsim R^{-\rho}$，$1<\rho<3/2$。取非零非负光滑紧支窗 $f,v$，支撑相隔正距离。令
$$
         F_i=\frac{f(i/R)}{n\sqrt g},\qquad v_i=v(i/R),\qquad
                   v_{ij}=\frac{v_i+v_j}{2}.
$$
在每条有 $v_e>0$ 的无向最近邻边 $e=ij$ 固定一个方向，读各实轴独立的真实高斯报告
$$
      O_e=\sqrt{\lambda v_e}(s_i-s_j)+\xi_e,\qquad
          \lambda=t/m,\qquad \xi_e\sim{\cal N}(0,I_N).
$$
报告用单位自旋，磁端点用 $\mathbf S=\sqrt2\,s$。给定 $O$ 的后验图仍只有最近邻边，权 $\beta+\lambda v_e$，另有梯度的伴随作用于报告产生的实向量场。记 $U_O$ 为这图上标记路不得接场的 $F,F$ 单桥质量，以 $\mathbf S$ 为端点单位。此量是[实向量场比较](../../continuity/real-wick.md#被标记的一条路)的 $2K^\circ(F,F)$。

## 结论

任取 $0<\epsilon<3/2-\rho$，$1\le t=t_R\le R^\epsilon$。令 $V=G(f,f)$，$G(x)=1/|x|$。存在 $c>0$，使
$$
       \boxed{\quad
         U_O\ge(V-o_{\mathbb P}(1))\exp(c t)
            \qquad\text{以趋于一的报告概率成立。}
        \quad}                                                       \tag{1}
$$
真实后验同窗磁二阶矩仍依概率有界，因为报告平均恰为零场二阶矩。特别 $t=R^\epsilon$ 时，(1) 给出幂指数增长。$N=3,4$ 时还可选一个与 $R$ 无关的有限 $t$ 使 $U_O\to\infty$ 依概率，见末节。

## 报告权和每条边的步数

令 $\Pi$ 为原零场图上单条 $F,F$ 桥，质量趋于 $V$。按[普通链](../traceaxis/active.md#普通链的绝对时间)取实际时间 $T_i$，末图平方半径 $q_i=1-T_i$，边 $e$ 在桥上走过的次数为 $n_e$，不计方向。$L^q$ 为按平方半径 $q$ 的原零场图取样，再读上式梯度报告（含剩余半径）所得的密度，相对标准高斯 $\gamma$。$L^1$ 是实际报告密度。逐条路先和余图，给出恒等式
$$
 U_O=\frac1{L^1(O)}\int L^q(O)e^A\,d\Pi,\qquad
 A=\sum_e n_e\log(1+\lambda v_e/\beta)
                    -\frac{\lambda}2\sum_{e=ij}v_e(T_i+T_j).         \tag{2}
$$
确实后验最近邻边中标记路上的副本各给 $1+\lambda v_e/\beta$。余图上正的额外边权和随机实场合成原报告似然，剩余的对角常数为式中末项，参见[长边版 (2)](report.md#标记路只保留自己的新增边)。

用 $H_{ij}=\langle z_i z_j\bar z_F^2\rangle$，有
$$
              \int T_i\,d\Pi=H_{ii}/2,\qquad
              \int n_{ij}\,d\Pi=\beta H_{ij}/2.                      \tag{3}
$$
第一式为一次时间切口，第二式标出一次穿越并删去该步。两个方向各给 $\beta/2$ 乘指定配对 $F,i$ 及 $j,F$ 的质量，后者为 $H_{ij}/2$，另一个方向同值。由[最近邻严格缺口 (1)](bond.md)及 $H_{ii}/b\to2\alpha(G*f)^2(i/R)$ 在报告支撑附近一致，
$$
                       \liminf_R\int(A/t)\,d\Pi>0 .                  \tag{4}
$$
这里可用 $\log(1+x)\ge x(1-O(\lambda))$，不必额外估计单边上界。

## 弱报告相对于标准高斯的集中

对任意只读路径和时间的 $0\le B\le1$，有
$$
    \left\|\int B(L^q-1)\,d\Pi\right\|_{L^2(\gamma)}
            \lesssim(\lambda\sqrt n)^{1/2},\qquad
     \|L^1-1\|_{L^2(\gamma)}\lesssim\lambda\sqrt n .                 \tag{5}
$$
写 $D$ 为带权梯度 $(Ds)_e=\sqrt{v_e}(s_i-s_j)$。对两份原图独立样本和固定实轴 $a$，置 $Y_a=(Ds^a)^\mathsf T D(s')^a$。由[周期梯度高斯支配](../replica/high.md#删去块均值的报告)，
$$
             1\le\mathbb E_0 e^{uY_a}\le e^{C n u^2}.
$$
确实先固定一份，梯度实源的逆 Laplace 二次型至多 $C\|Ds^a\|^2\lesssim n$，由变分公式即知。全轴之和也满足相同估计。对两份报告的高斯密度相乘积分，得到指数重叠，这就证明 (5) 第二式。

对于第一式，按两份 $B\,d\Pi$ 各自在末图读实际半径的自旋。上式中 $Y_a$ 改用这两份余图信号。所求范数平方为在此未归一测度下 $e^{\lambda\sum_aY_a}-1$ 的积分。用
$$
      |e^{\lambda\sum_aY_a}-1|
                     \le\sum_a |e^{N\lambda|Y_a|}-1| .
$$
每项只含一根轴，故可分别对两份余图用[单实轴支配 (2)](residual.md#给一根轴的支配和联合凸性)放回原图，代价是乘上另一轴的磁窗平方。该因子的二阶矩一致有界。再由 Cauchy 和原图的指数估计，
$$
  \mathbb E_0 (e^{N\lambda|Y_a|}-1)^2
       \le \mathbb E_0(e^{2N\lambda Y_a}+e^{-2N\lambda Y_a}-2)
                                =O(n\lambda^2),
$$
给出 (5)。因为 $\lambda\sqrt n\lesssim R^{\epsilon+\rho-3/2}$，此处有负幂余量。

(5) 的第一式在 $L^1(\gamma)$ 下以 $o(1)$ 误差亦可用于
$$
                 B=A/t,\qquad B=\mathbf1_E A/t                     \tag{6}
$$
的正负部，$E$ 为任意路径事件。具体地，在固定倍数盒 $D_0$ 上记 $I_i=\mathbf1_{\{T_i>0\}}$。由[不同访问点估计 (1)](../paint/scale.md#一条普通桥)及[时间矩](../polar/moment.md)，$\sum_{D_0}I_i/m$ 有一致二阶矩。按[同页次数控制](../paint/scale.md#高阶范数与热力学极限)，各点的总接合数有一致指数尾，盒内最大接合数 $J$ 的四阶矩至多 $C\log^4 R$。于是
$$
       |A/t|\le C(1+J)\sum_{D_0} I_i/m,\qquad
                   \int |A/t|^{4/3}d\Pi=O(\log^{4/3} R).
$$
这也可在具有全配对资料的扩充概率上核对。把 (6) 的正负部各截于 $\log^6 R$，用 (5) 处理截断项，余项对报告积分后按上述矩界趋零。

现在按 $L^q(O)\,d\Pi$ 的归一化用 Jensen。其质量依 (5) 为 $V+o_{\mathbb P}(1)$，且 $A/t$ 的积分由 (4)、(6) 有严格正下界，以趋于一的概率成立。$L^1\to1$ 且真实报告与 $\gamma$ 总变差趋零，代入 (2) 得 (1)。

## 三、四分量的固定剂量

写 $L=\sum_i v_iT_i/m$。在 $\Pi$ 下 $L$ 的所有固定阶矩有界，且
$$
 \lim_R\int L^k d\Pi
      =k!\alpha^k\langle f,G(vG)^k f\rangle,\qquad\alpha=1/\sqrt2.    \tag{7}
$$
这是[经验时间矩](../polar/moment.md#经验时间矩)与[固定桥数的比较](report.md#固定数目旧桥的实际时间)，此处标记窗为 $v$。右侧至多 $k!C^k$，故确定唯一的弱极限 $\nu$。以 $\sqrt v G\sqrt v$ 的最大特征值和非负特征函数测试，$\sqrt v G f$ 与该函数内积严格正，因此 $\int e^{sL}d\nu=\infty$ 对充分大的有限 $s$ 成立。

对每个 $a\ge0$，置 $E=\{L\ge a\}$。有
$$
 \liminf_R\left\{
    \int_E\frac At\,d\Pi
     -\left(\frac{\kappa+1}\beta-3+
                \frac{3\beta\kappa}{(N+6\beta)(\kappa+2)}\right)
                            \int_E L\,d\Pi\right\}\ge0.              \tag{8}
$$
其中 $\kappa=N/2$。证明如下。令 $B_i$ 为桥中连续出现 $i\to j\to i$ 的次数，$j$ 遍历邻点。按到访次数计，每个点至少有 $I_i+B_i$ 次，因为每次这样的回步对应严格晚于第一次的独立一次到访。$v$ 的支撑不含桥的两端，故
$$
           \sum_e v_e n_e\ge\sum_i v_i(I_i+B_i).
$$
按[访问点经验律 (1)](../paint/scale.md#一条普通桥)，在 $L^1(d\Pi)$ 下
$$
 \frac1m\sum_i v_i I_i=(\kappa+1)L+o(1),\qquad
          \frac1m\sum_i v_iT_i^2=\frac2{\kappa+2}L+o(1).
$$
在原桥 $i$ 处切时间并插入两步 $i\to j\to i$，中间只在 $j$ 停留一次，得到一次标出的回步。倒过来删去这两步和中间停留，合并两份在 $i$ 的停留，原切口的积分为 $T_i$。新增停留使 $L$ 不减。由[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)有
$$
      \int_E B_i\,d\Pi\ge
           \frac{\beta^2}4\sum_{j\sim i}\int_E T_i
                     \int_0^{q_j}\frac{H_N(q-u\delta_j)}{H_N(q)}
                                                    du\,d\Pi .
$$
此处 $H_N(q)=Z_N(q)\prod_i q_i^{\kappa-1}$。内积分至少为 $2q_j/(N+6\beta)$，因为换变量 $q_j-u=q_j w^2$ 后，改变配分最多付因子 $e^{-6\beta(1-w)}\ge w^{6\beta}$。又由 $2T_iT_j\le T_i^2+T_j^2$ 和窗的平滑性，
$$
 \frac1m\sum_{i,j\sim i}v_i T_i q_j
      \ge 6L-\frac6m\sum_i v_i T_i^2-o_{L^1}(1)
       =\frac{6\kappa}{\kappa+2}L+o_{L^1}(1).
$$
窗平移的误差由固定大盒的总时间矩控制。将上述下界合并，杀死项 $\sum_{e=ij}v_e(T_i+T_j)/(2m)=3L+o_{L^1}(1)$，得 (8)。对数的线性化误差亦由 (6) 证明中的矩界与 $\lambda\to0$ 的幂余量支付。

对 $N=3,4$，(8) 中的系数 $d$ 严格正。用[三维格林值上界](../../ising-ii/random.md#三维磁化起点在严格收缩区内) $\beta\le0.2529N$ 即可。$N=3$ 时第一项已大于三，$N=4$ 且 $\beta\le1$ 时亦直接成立，$1<\beta\le1.0116$ 时第一项至少 $3/1.0116$，最后一项至少 $3/(2\cdot10)$。

取 $\eta>0$ 使极限测度在 $\eta$ 的指数矩无穷。沿一列趋于无穷的连续点 $a$ 必有 $\nu([a,\infty))\ge e^{-2\eta a}$，否则尾积分给出有限指数矩。对其中每个固定 $a$，将 (2) 限制到 $E$ 再按此事件的归一化测度用 Jensen。由 (5)、(6)、(8)，得到以趋于一的报告概率
$$
           U_O\ge \tfrac12\nu([a,\infty))
                               \exp(t d a/2).
$$
固定 $t>4\eta/d$，沿上述 $a$ 后送到无穷，即证所述依概率发散。后续的[步数条件均值](distance.md)不需要回步的数值估计，给出所有固定有限 $N\ge3$ 的固定剂量结论。上述未接场核的发散仍不等于真实磁化率的发散。
