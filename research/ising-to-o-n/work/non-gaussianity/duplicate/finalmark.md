# 只在末枚时间留下奇异标签

**研究推导，待复核。** 在[常规时间的预报与终止](subclock.md#预报与终止)的三维零场最近邻三、四分量球面上，仍用偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、向外幂及有效尺度。$E$ 是共同常规时间集，$H$ 表终点前没有整段失去常规时间。时间用 $w=f/(\alpha p_f)$ 改钟，终点核为 $P(x,dz)=G(x-z)f(z)\,dz/p_f(x)$。本页保留同一份聚点中的弱桥和末图圈。只把末枚时间限在 $E$ 或其补集，较早的时间不受限制。

## 一次递推

在 $0<t_1<\cdots<t_j<T$ 取 $j$ 枚时间，读 $X_{t_1},\ldots,X_{t_j},B$。以 $M_j$ 记其均值测度，$M_j^H,M_j^b$ 分别在 $H,H^c$ 上计。$M_0$ 即终点律。令 $S_j$ 是在 $t_j\notin E$ 上的同一均值测度。对末变量加一段的算子记作
$$
    (\mathcal A M)(d\mathbf x,dy,dz)=M(d\mathbf x,dy)P(y,dz).
$$
于是参考次序为 $Q_j=\mathcal A^j M_0$。对全部 $j\ge1$，
$$
       \boxed{\quad
         M_j=\mathcal A M_{j-1}^H+S_j,\qquad
         M_j-Q_j=\mathcal A(M_{j-1}-Q_{j-1})
                              +S_j-\mathcal A M_{j-1}^b .
           \quad}                                                   \tag{1}
$$
事实上，前 $j-1$ 枚在各自的有界位置窗上作有序时间积分，以 $t_j$ 作严格上限，得一份连续可预测读数。由[补偿式 (1)](lastclock.md#结论)及[可预测延拓](subclock.md#预报与终止)，若 $t_j\in E$，可把这些积分的严格上限换成 $T$，第 $j$ 枚窗在 $B$ 读，终点另接 $P$，整份加指示 $\mathbf1_H$。任意阶有界窗的截断用总时间高矩。这便给出首式，次式相减即可。

## 分量数这一阶

按[共同误差 (1)](../harmonic/rankword.md#一条主路及其余圈)，在每个 $j<N$ 有 $M_j=Q_j$。因而
$$
  \boxed{\begin{aligned}
       S_j&=\mathcal A M_{j-1}^b             &&(1\le j<N),\\
       S_N&=\mathcal A M_{N-1}^b+\delta_w,\qquad
         d\delta_w=\prod_{i=1}^N w(x_i)\,d\delta .
  \end{aligned}}                                                    \tag{2}
$$
$\delta$ 是原始定标时间的共同误差。第二行的差对全部时间位置对称，即使把任一指定位置另排到末位也成立。极限中的不同时间等高以及时间与终点等高均可由一访和二访排除，故上式可以在整个 $D$ 的乘积上使用。特别对任意有界非负 $\phi$ 及 $0\le k\le N-2$，
$$
        \mathbb E\int_{(0,T)\setminus E} t^k\phi(X_t)\,dt
                      =\mathbb E[\mathbf1_{H^c}T^k\phi(B)] .
$$
这只用第一行对所有较早的窗取一，乘回 $k!$。因为保留了当前实际时刻以前的任意 $k$ 枚标记，第一行的末端预报已经对这一批较早的测试取等。

另记 $\mathcal L$ 为 $M_{N-1}^b$ 对 $Q_{N-1}$ 的密度，可取 $[0,1]$ 值。若 $Q_\pi$ 为按排列 $\pi$ 给出同一组位置变量的参考测度，$\pi_*$ 表依该排列放回原坐标，则
$$
       (\delta_w)_-
          \ \le\ \min_\pi
              \big\{ \mathcal L(x_{\pi_1},\ldots,x_{\pi_N})
                                                        Q_\pi\big\},
       \qquad
       (\delta_w)_+ \ \le\ \min_\pi\pi_* S_N .                     \tag{3}
$$
最小值按对共同控制测度的密度取。两式都由 (2) 两侧的非负测度得到。前一项在[纯主路给出的负部上界](../harmonic/rankword.md#所余密度的上界)中逐个次序加上了该次序前 $N-1$ 枚和真实终点下的条件坏概率。

## 先限制较早位置的费用

在 (2) 中将前 $N-1$ 枚限制在有序位置集合 $A$，以 $G_A(t)$ 表严格在 $t$ 以前的相应积分。对受这些位置限制的正负两部，有
$$
 \begin{aligned}
  (\delta_w)_-(A\times D^2)
       &\le \mathbb E[\mathbf1_{H^c}G_A(T)],\\
  (\delta_w)_+(A\times D^2)
       &\le \mathbb E\int_{(0,T)\setminus E}G_A(t)\,dt .
 \end{aligned}
$$
此处 $G_A$ 的各窗均取一，只留位置限制。若 $A$ 是全域，则对每个 $0<\epsilon<1$，
$$
                 \|\delta_w\|_{\rm TV}
                    \lesssim_\epsilon \Pr(H^c)^{1-\epsilon}.
$$
首项用 $T$ 的高矩作 Hölder。次项在 $\mathbb E\,dt$ 限 $0<t<T$ 的有限测度中作 Hölder，再用[共同缺失时间 (2)](lastclock.md#结论)。这里没有把 $E^c$ 的整段时间替换为坏事件，亦未得到 (2) 第二行中两份正测度相同。
