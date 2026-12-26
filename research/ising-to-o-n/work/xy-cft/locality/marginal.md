# 追加一行的边际信息是紧二次型

**条件定理，研究推导待复核。** 用[最优高斯观测](attainment.md)的记号，$\mathcal H=\mathcal H(D)$，$F$ 为有限或可数窗表，$\|F\|_{\rm HS}^2\le A$，$\mathcal J$ 为特殊共形速度得分的二阶矩。以 $[F,t a]$ 表另加一份 $t\Phi(a)$ 加独立标准高斯，$a\in\mathcal H$。存在正半定紧算子 $B_F$，使
$$
    \boxed{\quad
      \mathcal J([F,t a])-\mathcal J(F)
         =t^2\langle a,B_F a\rangle+O_A(|t|^3)
                           \qquad(\|a\|\le1).
       \quad}                                                       \tag{1}
$$
常数可依赖场和球，但对窗表的维数及选择一致。$F$ 在 Hilbert–Schmidt 范数中收敛时，$B_F$ 在算子范数中收敛。且
$$
                   \mathcal J(F)>0\quad\Longrightarrow\quad
                              B_F\ne0.                              \tag{2}
$$

## 有限表的增量等式

写 $p,\dot p$ 为原报告相对于标准高斯的密度及特殊共形导数，$S=\dot p/p$。追加后的密度写 $p_t(y,z)$，导数写 $q_t(y,z)$。其中 $z$ 是额外的实报告，$q_t$ 中所取的导数包括追加行的场变形，不是关于 $t$ 的导数。以
$$
            dP=p(y)d\gamma_d(y)d\gamma_1(z),\qquad
                  r_t=p_t/p,\qquad V_t=q_t/p-S r_t .
$$
则 $r_0=1,V_0=0$。积分掉额外一行时两种密度都回到原来的密度，所以
$$
                \mathcal J([F,t a])-\mathcal J(F)
                         =\int |V_t|^2/r_t\,dP .                    \tag{3}
$$
只有 $V_t$ 在零处的一阶项有贡献。相应导数为 $z$ 乘一个关于 $a$ 线性的函数，直接在带噪密度中对信号强度微分即可。也可用下文的复积分来解释粗糙窗时的微分。

## 统一的导数估计

取 $t_0>0$ 足够小，只依赖 $A$ 和固定背景常数。在 $|t|\le 2t_0$ 的复盘中，存在一份上盖 $M=M(y,z)\ge p(y)$，使
$$
       |p_t|+|q_t|\le M,\qquad \int M^{1+\eta}\,d\gamma_{d+1}\le C_A,
     \qquad |q_t|^2\le M p_t\quad(t\text{ 实}).                       \tag{4}
$$
这里 $\eta>0$ 固定，允许增大 $M$ 的常数。具体按[密度移位 (5)](readout.md#与维数无关的密度上盖)，原坐标仍作优化，额外坐标的移位取 $z$。特征函数的复输入是
$$
                  F U-i F v+t(u-i z)a ,
$$
其中 $U,u$ 为标准高斯，$v$ 为原报告中的优化变量。故按该页复源界 (4)，在足够小的各个复变形盘内，被积的特征函数绝对值至多
$$
      C\exp\big(C_1\|F v\|^2+\xi\|F U\|^2+C_1 t_0^2(u^2+z^2)\big),
$$
$\xi$ 先取足够小。再作高斯积分及 $v$ 的优化，得到 $C_A W_C(y)\exp(C_1 t_0^2 z^2)$ 型的上盖，$W_C$ 用该页 (6) 增大固定常数。它有统一 $1+\eta$ 阶矩。对场的复变形参数用 Cauchy 并利用实轴上的非负性，如该页 (7)，便得到 (4)。上述积分在 $t$ 上全纯；在 $t=0$ 取一次导数时，解析函数的一次微分对 $a$ 线性。

置 $D_0=M/p\ge1$。由 $p\ge e^{-A/2}$，有 $E_P D_0^{1+\eta}\le C_A$。另设 $X_a=\Phi(a)$，原报告为 $Y$。实 $|t|\le 2t_0$ 时，
$$
             r_t(y,z)=E[e^{t z X_a-t^2 X_a^2/2}\mid Y=y] .
$$
故 $r_t,r_t^{-1}$ 及 $r_t$ 的前两阶导数的绝对值均受同一 $N\ge1$ 上盖，且 $E_P N^l\le C_{A,l}$ 可对任一预定的大固定 $l$ 成立，只须再缩小 $t_0$。事实上用条件 Jensen 处理倒数，可取
$$
        N=C E\left[(1+|z|+|X_a|)^8
                       e^{2t_0 |z X_a|+2t_0^2 X_a^2}\mid Y=y\right],
$$
再用[磁窗的亚高斯界](../smoothing/wave.md)及独立标准高斯 $z$。这里 $\eta$ 在缩小 $t_0$ 时保持不变。

实轴上 $|q_t/p|\le(D_0 N)^{1/2}$，复盘中则只有 $D_0$。对任意小的固定 $\epsilon>0$ 可得
$$
        \left|\partial_t^j(q_t/p)\right|
                    \le C_{A,\epsilon}D_0^{1/2+\epsilon}N^{1/2}
                  \quad (j=1,2,\ |t|\le t_0,\ t\text{ 实}).          \tag{5}
$$
取整数 $k$ 足够大，以步长 $b=t_0 D_0^{-\epsilon/2}/(4k)$ 从 $t$ 起取 $k$ 个等距节点。对次数小于 $k$ 的 Taylor 多项式用插值求 $j$ 阶导数，系数绝对和至多 $C_k b^{-j}$。余项按 (4) 及 Cauchy 至多花 $C_{A,k}D_0 b^{k-j}$，取 $(k-2)\epsilon\ge1$ 即证。

先取 $\epsilon$ 足够小，再取 $l$ 大，按 Hölder 得到某个 $\eta'>0$，
$$
   \sup_{|t|\le t_0}
     \left(\|V_t'\|_{2+\eta',P}+\|V_t''\|_{2+\eta',P}\right)\le C_A .
$$
此处 $S$ 用 $|S|\le\sqrt{D_0}$。同时可取
$\|r_t^{-1}-1\|_{(2+\eta')/\eta',P}\le C_A|t|$
由 $N$ 的高矩直接得到。故 (3) 等于
$$
                          t^2 E_P|V'_0|^2+O_A(|t|^3).
$$
这给出有限表上的有界正半定二次型 $\langle a,B_Fa\rangle=E_P|V'_0|^2$ 以及统一余项。

## 从可数表到紧算子

先注意 $\mathcal J$ 在每个 Hilbert–Schmidt 范数球上一致连续。若两列窗表的 Hilbert–Schmidt 距离趋零，总方差一致有界，则[可数表公式 (3)](attainment.md#可数表)中的复源相差在二阶中趋零。$B=\chi,\mathcal D_{K_e}\chi$ 在每个复范数球上有统一 Lipschitz 界，由[全矩变分](covariant.md)的级数逐项微分即可。故被积项依概率相差趋零，按该公式后的截断及高斯积分论证，条件平均也依概率相差趋零。再用[密度的统一矩 (2)](attainment.md#可数表)即得。

由此先固定非零 $t$，(3) 左边关于 $F$ 的连续性对 $\|a\|\le1$ 一致。再用统一余项，取 $t\to0$，得有限表上的 $B_F$ 对 $F$ 一致连续，使用自伴算子的单位球二次型上确界。因而对可数表有算子范数延拓，(1) 仍成立。

有限表 $F$ 固定。若 $\|a_n\|\le1$ 且 $a_n\rightharpoonup0$，对任意固定 $t$，
$$
                 \mathcal J([F,t a_n])\longrightarrow\mathcal J(F).
$$
上界用[独立弱余项 (5)](attainment.md#对弱余项保留独立信号)，下界用投影。故由 (1)，$\limsup_n\langle a_n,B_F a_n\rangle\le C_A |t|$。送 $t\to0$，得 $B_F^{1/2}$ 紧，因而 $B_F$ 紧。对可数表用算子范数逼近。

## 何时全部边际信息都为零

若追加的窗 $a$ 取原表中的 $f_i$，有限表上有
$$
       \langle f_i,B_F f_i\rangle
                      =\int |\partial_{y_i} S|^2 p\,d\gamma_d .     \tag{6}
$$
事实上在 $t=0$，
$$
       \partial_t p_t=z(y_i p+\partial_{y_i}p),\qquad
             \partial_t q_t=z(y_i\dot p+\partial_{y_i}\dot p).
$$
因新增信号与第 $i$ 个信号相同，第一式由标准高斯密度微分得到；第二式可在每个实变形时先用第一式，再对变形取导数。复积分 (5) 的局部求导允许交换，也可由光滑窗逼近。故 $V'_0=z\partial_{y_i}S$，得到 (6)。

若 $F$ 可数且 $B_F=0$，以前 $n$ 列为 $F_n$，写原得分为 $S_n$。对每个固定 $i$，(6) 及算子范数收敛给
$$
       \int |\partial_{y_i} S_n|^2\,d\gamma\to0
$$
因 $p_{F_n}$ 有统一正下界。按一维高斯 Poincaré，$S_n$ 与其抹去第 $i$ 个坐标的条件均值在 $L^2(\gamma)$ 中相差趋零。另一方面 $S_n$ 在原可数报告的真律下是极限得分的条件均值，二阶收敛，故由密度下界也在 $L^2(\gamma)$ 中收敛。极限得分在标准高斯下可抹去任一有限组坐标，因各坐标的积分可交换。由独立尾平凡，它为常数。真律与标准高斯等价，得分真均值为零，故 $\mathcal J(F)=0$，证得 (2)。
