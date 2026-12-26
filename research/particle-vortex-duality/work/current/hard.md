# 双端锁角使普通磁窗读到每个真实柱荷

**条件定理，研究推导待复核。** 取三维最近邻临界自由 XY。写 $v_s^2=X_{\beta_\chi}(s)/s^3$。只加[临界整格中间正场检验 (2)](screened.md)，可让场剖面随整数 $s$ 改变。特别可用[有限自由环检验](../../../ising-to-o-n/work/xy-cft/winding/replace.md)中把 $\sqrt{G(se_1)}$ 换成 $v_s$ 的版本，因为补回内外时压强只减。由[一次压强门槛](../../../ising-to-o-n/work/xy-cft/surface/warm.md)已知标准柱一致界。考虑两种列。

* $b_R=\beta_\chi$。不加磁收敛或共形假设。
* [热磁尺度条件](screened.md)下，$0\le\beta_\chi-b_R\le L/T_R$，$L$ 固定。则 $R m_{\rm ax}(b_R)$ 有界，由[实际升温的短距保留 (2)](../thermal/hot.md#同一原列的结论)。

两者均用临界磁单位 $v_R$。设 $\Lambda$ 为格边长 $W$ 的正方截面，$c\le W/R\le C$。侧壁自由，时间无限。令 $a_q=R E_q^{\rm fr}(W)$，$q\ge1$ 固定。正时间段 $1\le t/R\le 3$ 内令
$$
         B_R=\left(\frac{1}{R^3 v_R}
                     \sum_{1\le t/R\le3,\,x\in\Lambda}
                                    z_{t,x}\right)^q .
$$
记 $\Theta$ 为时间零整层反射并共轭，$\tau_n$ 为时间平移 $n$ 步。

## 有限格距结论

对充分大 $R$ 和任意 $n\ge0$ 同时成立
$$
    \boxed{\qquad
      c_q(1+T)^{-20q} e^{-Ta_q}
        \le \langle(\Theta B_R)\tau_n B_R\rangle_\Lambda
        \le C_q e^{-Ta_q},\qquad T=n/R .
          \qquad}                                                   \tag{1}
$$
常数允许依赖所列尺度条件和紧段。若 $\nu_R$ 是 $B_R$ 的正转移谱测度，物理能量变量为 $E=-R\log P$，则
$$
       \nu_R([a_q,a_q+u])
                \ge c_q\left(\frac{u}{\log(e/u)}\right)^{20q}
                                        \qquad(0<u\le1).            \tag{2}
$$
不声称原格首态本身有一致正谱权。(1) 上盖由正转移与零时磁 Wick 界即得。对 (1) 取 $T$ 为 $A_q u^{-1}\log(e/u)$ 向上取至格点时间，乘 $e^{Ta_q}$。带外贡献至多 $C_q e^{-Tu}$，取 $A_q$ 足够大即得 (2)。

## 一张硬片换成普通磁腿

设 $0<\eta\le\eta_0$，$\eta_0$ 充分小依赖固定紧段。先设 $\eta R\ge D_q$，$D_q$ 是充分大的常数。将截面四边各内缩 $\lceil\eta R\rceil$ 格，所得格宽记为 $W'$。在时间 $t_0$ 的内缩方片 $A$ 钉零角。距该时间至少 $2R$ 的地方放 $q$ 枚正荷外腿，表记作 $P$。外部允许其它铁磁网络，包括多腿所在的同一个自由角。
令 $C_A$ 和 $C$ 分别为钉片后与原图上的角色期望，$U$ 是 $|t-t_0|\le R/2$ 的整截面时间带。则
$$
     C_A(P)\le C_q\eta^{-5q}
         (R^3v_R)^{-q}\sum_{y_1,\ldots,y_q\in U}
                                    C(P-y_1-\cdots-y_q).           \tag{3}
$$
右边可只取与柱壁相距至少 $\eta R/2$ 的点。

按[硬端替换的直接配偶 (6)](../../../ising-to-o-n/work/xy-cft/winding/replace.md#每次只保留有明腿直接到达的支撑)，将 $A$ 分成直径至多 $\delta_q\eta R$ 的小片，至多 $C_q\eta^{-2}$ 片。只须相加至多 $q$ 片全正的读数，项数 $O_q(\eta^{-2q})$。对每一项按[多座硬盒的合并](../../../ising-to-o-n/work/xy-cft/winding/crown.md#从一座硬盒到同一外壳上的多座硬盒)取至多 $q$ 座盒，各自十倍盒互离，盒半径在 $[\delta_q\eta R,2\cdot21^q\delta_q\eta R]$。先取 $\delta_q$ 充分小使所有十倍盒都满足上述边距及时间带限制，并使半径至多 $\rho R$。扩大钉扎用 Ginibre。$\rho$ 是下一步固定的一次替换所需尺度比例。

在这些不交盒内一并运行[缩盒递归](../../../ising-to-o-n/work/xy-cft/winding/replace.md#可缩小的待处理盒)。说明所需压强及常数。

* 递归中每次只需 $Q_{10l}$ 自由盒中某个依赖 $q$ 的小门槛。临界情形按[整格转自由盒](../../../ising-to-o-n/work/xy-cft/winding/pressure.md)取 $\rho=1$，升温时按[升温压强](screened.md#从整格到自由盒)取 $\rho$。门槛先按递归的几何选好，与第一次覆盖的 $\delta_q$ 无关。$l$ 小于固定下限时直接换成邻层有界软场。
* 一次软场上盖为 $U_q/(l^3 v_l)$。由[两尺度比较 (1)](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)，$v_l\gtrsim v_R$ 对 $l\le R$ 成立。每条分支若发生 $k$ 次余项缩盒，最小半径仍至少为 $\xi_q^k\delta_q\eta R$，$0<\xi_q<1$。于是每份末端软场至多为 $C_q\xi_q^{-3k}\eta^{-3}/(R^3v_R)$。直接抽配 $q$ 根外腿后可用同一个 $U$ 中的零场和式。该叶的损失为 $C_q\eta^{-3q}\xi_q^{-3kq}$，叶数至多 $A_q^{k+1}$，另有 $k$ 份可任意压小的固定余项系数。几何级数求和后加上初始覆盖费用，即为 (3)。

外图有锁角时，先在十倍盒外用有限星形强边，保持这枚角为自由角。上述比较只用完整小盒内的场与边，故可在有限图先取锁角极限。

## 两端共用同一图

在时间 $-m,n+m$ 各放上述方片，$m=\lfloor 2R\rfloor$。把每一片分别锁成一枚自由角 $\alpha,\omega$，记
$$
                     b_q=E_{\rm 锁}\cos(q(\omega-\alpha)).
$$
先用角色的增边单调删至两片间宽 $W'$ 的短柱，保留端层整片的两枚角。由[中间层接线](../../../ising-to-o-n/work/large-charge/bracket.md#下界与中心常数)，
$$
       b_q\ge \exp\{-(n+2m)E_q^{\rm fr}(W')\}
                    \ge c_q e^{-Ta_q-C_q T\sqrt\eta}.              \tag{4}
$$
第二步用[横宽平方根模 (1)](slit.md)及物理能量有界。

另一方面用共同转角把 $\alpha$ 钉到零，$\omega$ 的正 $q$ 次矩即 $b_q$。用 (3) 替换第一片，图上第二片仍接成一枚自由角，第一片处恢复普通边及角。再改用 $\omega$ 作零角，对每张负腿表取共轭后用 (3) 替换第二片。两步可在有限图成立后取柱极限。所有所得角色矩非负，两个时间带落在 $\Theta B_R,\tau_n B_R$ 所用区间，故
$$
              b_q\le C_q\eta^{-10q}
                              \langle(\Theta B_R)\tau_n B_R\rangle_\Lambda .
$$
取 $\eta=\eta_0(1+T)^{-2}$，在 $\eta R\ge D_q$ 的范围即得 (1)。

若 $\eta R<D_q$，改用两张**不内缩**的整片，(4) 首个下界使用 $W$ 本身。每次在正钉时删去片，向相邻点加至多 $6\beta_\chi$ 的正场，随即补回所删点和边使角色均值只增。按[直接软场抽配 (7)](../../../ising-to-o-n/work/xy-cft/winding/replace.md#每次只保留有明腿直接到达的支撑)，此时两端的总损失至多 $C_q (R^3v_R)^{2q}\le C'_q R^{6q}$。因 $R\le C_q(1+T)^2$，这也足够。全程没有在有界面密度下让 $q$ 依赖格距。

## 极限中每个固定的宽度

(1) 在 $q=1$、固定 $T$ 给出正的分离配对下界。增边到全格并逐点压到时间轴，得对每个固定 $d>0$
$$
                        G_{b_R}(\lfloor dR\rfloor e_1)
                                             \asymp_d v_R^2 .       \tag{5}
$$
确实取 $T>d+1$ 即得下界，上界用临界两尺度估计。特别在临界列，(5) 不以非零磁极限为前提。这还给 $X_{\beta_\chi}(R)$ 的任意两尺度严格正增长幂。每个二进壳的全部点值都至少为 $c v_R^2$，用 $\ell^1$ 位置下夹及 (5)，故 $X_{\beta_\chi}(\lfloor R/2\rfloor)\le(1-c') X_{\beta_\chi}(R)$。这里未给增长幂大于一。

固定 $W/R\to K>0$，沿柱内磁矩收敛的任何列。全格磁矩与质量允许进一步选列，(5) 保证非零分离磁二点。按[自由柱的可见荷能量](../thermal/visible.md#窗口无关性)，每一份固定的非零非负光滑内窗乘积都见同一底层 $e_q(K)$。在 (1) 中先送格距，取 $a_q$ 的任一聚点 $a$。指标窗可在反射配对中用紧支内窗逼近，因为镜像两排内全部同号，每一配对都要跨越正距离，边界薄带只付其体积。由此指标窗的极限谱也在 $[e_q(K),\infty)$。令 $T\to\infty$ 即得 $e_q(K)\le a$，而格点谱上界给 $e_q(K)\ge a$。因此沿给定柱列，
$$
                R E_q^{\rm fr}(W)\longrightarrow e_q(K).
$$
在稠密表共同选列时，各正宽度也同时得到，见[普通内窗的连续性](slit.md#普通内窗的连续性)。固定 $q$ 时，$e_q$ 局部 $1/2$-Hölder。

最后取任意一份全格磁场极限。由[固定面密度宽板 (3)](../thermal/planar.md#结论)、[真能量的对角用法](column.md#平面化学势)，在同列的化学势压强聚点 $G$ 上有
$$
               \boxed{\qquad I_{\rm mag}=G^*,\qquad M=\mu .\qquad} \tag{6}
$$
这里 $M$ 是该磁场的质量，$\mu$ 是取到的原格 $R m_{\rm ax}(b_R)$ 极限。第二式由原点右导数和[零压区](../thermal/chemical.md#先取格距极限)给出。凸共轭唯一决定 $G$，故沿该全格磁列不必再抽选这两项。这里没有要求真流通过磁预测恢复，没有从 (6) 推出正热剂量的质量一定严格为正。若只需某个固定的 $q$ 及以下各柱荷能量取等，只需临界压强低于一个相应的固定正门槛。此时 $q=1$ 已给 $M=\mu$，可用[稀疏磁窗 (5)](../thermal/array.md#从短柱读数到长柱读数)及[一荷窄柱](../thermal/strip.md)送宽至无穷，或直接由 $M\le e_1(K)$ 送宽。
