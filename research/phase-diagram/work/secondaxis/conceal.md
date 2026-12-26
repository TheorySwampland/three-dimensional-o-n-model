# 两温度记录下的实际绕孔闭迹

**研究推导，待复核。** 用[两温度披露](../xy/conductance.md#另一轮披露)加强[厚环的电流读数](circulation.md)。在小耦合图中真实做一次配对，可以同时估计全部物理闭迹在任意预先选出的箭头组上承担的带方向通量。由此给出条件于同一记录的大量可能绕孔闭迹。以下不要求这些候选在一次配对中同时出现。

## 同一张表上的闭迹

在自由厚方环 $V_r$ 上，大图取 $t$，小图取 $b$，$0<b<t<\infty$。取独立的两份真空 $U,V$，依次对应两图。记 $\mathcal R$ 为合计无向次数 $k$、每条键的全部随机副本编号，以及在 $U$ 中以概率 $s$ 逐支独立标记的副本和方向，$0\le s<1-b/t$。令
$$
                   \delta=\frac{1-b/t-s}{1-s}.
$$
在 $V$ 上另作独立的逐点均匀入出配对，得有向闭迹族。以 $d_\gamma$ 表示闭迹 $\gamma$ 在**全部编号副本**上的带方向指示向量，每个坐标为 $0,\pm1$。对任意依 $\mathcal R$ 选择的实向量 $v$，有
$$
 \boxed{\begin{aligned}
   \mathbb E\left[\sum_\gamma d_\gamma d_\gamma^{\mathsf T}
                                            \ \middle|\ \mathcal R\right]
                   &\preceq (4\delta^2)^{-1}\mathrm{Id},\\
   \Pr\left(\max_\gamma |v\cdot d_\gamma|\ge h\ \middle|\ \mathcal R\right)
                   &\le 4\exp(-2\delta^2 h^2/\|v\|_2^2)\qquad(h>0).
 \end{aligned}}                                                      \tag{1}
$$
零向量时右侧按零计。这里的矩阵上界是逐记录的，常数不依赖环大小和已报方向。

确实可将 $v$ 在已报副本上设为零。再在剩余大图副本上以概率 $\delta$ 独立披露。给定完整记录，两列 $\sigma,\xi$ 在每份相容平衡定向上独立同律。置 $X=v\cdot\sigma,\ Y=v\cdot\xi$。则 $(X+Y)/2$ 是大图净读数，$(X-Y)/2$ 是小图净读数。以 $T$ 为第二轮披露的大图净读数除以 $\delta$。条件于 $\mathcal R$ 有
$$
 \mathbb E[e^{\lambda(X-Y)/2}\mid\mathcal R]
 \le\prod_{\pm}\mathbb E[e^{\pm\lambda((X+Y)/2-T)}\mid\mathcal R]^{1/2}
 \le\exp\big(\lambda^2\|v\|_2^2/(8\delta^2)\big).
$$
第一步在完整记录上分离两列，减去共同的 $T$，再对第二轮披露用 Cauchy。末步先给定两份实际流、编号与第一轮披露，$T$ 为条件无偏估计，逐支 Hoeffding 即可。该证明直接允许 $v$ 以编号为坐标，无须同一底边所有编号取同值。

固定两份无向表、第一轮披露和小图的无向配对后，小图闭迹都可独立公平反向。于是小图净读数的条件二阶矩是 $\sum_\gamma(v\cdot d_\gamma)^2$，按前式二阶项即得 (1) 首行。若某个闭迹读数的模至少 $h$，给其它圈任意方向，该圈的两种方向中至少一种使总读数的模至少 $h$。用前式的双侧尾界至多再乘二，得 (1) 次行。

## 任何可选的少量副本

沿用[连续辐角增量](circulation.md#两种取样) $a_i=a_{e(i)}$，记
$$
     w_\gamma=a\cdot d_\gamma,\qquad
     w_\gamma(T)=\sum_{i\in T}a_i d_\gamma(i).
$$
任取由 $\mathcal R$ 选出的编号集 $T$，(1) 立即给
$$
        \Pr\{\max_\gamma |w_\gamma(T)|\ge u\mid\mathcal R\}
                         \le 4\exp(-c_\delta u^2r^2/|T|).            \tag{2}
$$
例如令 $b\le\beta_c$，取普通严格幂 $1<p<3/2$。写 $p_i(\mathcal R)$ 为给定记录后副本 $i$ 属于小图非零绕数闭迹的概率。按[实际步数上界](circulation.md#配对步数)，$\mathbb E\sum_i p_i(\mathcal R)\le Cr^{3-p}$。给定 $0<q<p-1$，取
$$
         T=\{i:p_i(\mathcal R)\ge r^{-q}\}.
$$
由 Markov，任取 $0<\epsilon<p-1-q$，除概率 $O(r^{-\epsilon})$ 外有 $|T|\le r^{3-p+q+\epsilon}$。代入 (2) 后，任取 $0<\zeta<(p-1-q-\epsilon)/2$，以趋一概率，**每条**小图闭迹都满足 $|w_\gamma(T)|< r^{-\zeta}$。特别每条真正绕孔的闭迹都必须用至少 $c r$ 个后验概率低于 $r^{-q}$ 的副本。

## 同一记录中的候选数

设 $\beta_\chi\le b\le\beta_c$，$r$ 取[厚环奇绕数下界](annulus.md#结论和输入)的正下密度尺度列。假设开温带时可取 $\beta_\chi<b<t\le\beta_c$。则以不小于固定正数的概率，$\mathcal R$ 具有以下性质。有至少
$$
                                  \exp(c r^{p-1})
$$
条不同的可能小图闭迹，每条都能在给定记录的某份相容配对中出现，长度至多 $C r^{3-p}$，且 $w_\gamma\ne0$。任选其中两条不同的 $\gamma,\gamma'$，有
$$
          |w_{\gamma'}(\mathrm{supp}\,d_\gamma)|<1/4,\qquad
                     |d_\gamma\cdot d_{\gamma'}|<r/100.               \tag{3}
$$
首式对两种次序都成立。特别连编号支撑也互不相同。

事实上奇通量概率至少 $c_0>0$，同时小图的非零绕数闭迹总步数期望至多 $C r^{3-p}$。取 $C_1$ 充分大，存在一条非零绕数闭迹且其长度至多 $C_1r^{3-p}$ 的概率至少 $c_0/2$。故以正概率取得一份 $\mathcal R$，条件于它的同一事件概率至少 $c_0/4$。

固定此记录。条件于上面的成功事件，按固定次序选一条这样的圈，独立重复 $\lfloor e^{c_2 r^{p-1}}\rfloor$ 次。给定其中一次所选 $\gamma$，对另一次的原小图配对依次用 (2) 取 $T=\mathrm{supp}\,d_\gamma$，以及 (1) 取 $v=d_\gamma$。因 $|T|=\|v\|_2^2\le C_1 r^{3-p}$，违反 (3) 的概率至多 $C'e^{-c_3 r^{p-1}}$。对成功事件条件化只需乘 $4/c_0$。以 $2c_2<c_3$ 对所有有序对取并，得到满足要求的确定选择。

(3) 只控制带方向的量。它不控制公共副本数，也不要求两条候选圈可以放在同一份配对里。另需注意大图温度 $t$ 在 (1) 中可高于 $\beta_c$。若要用该现象排除开温带，还需使用大图也具有严格衰减的条件。
