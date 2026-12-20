# Q1　同址计数的泊松极限与给定总副本数的估计

取[同址标签](contact.md)的 $\mathbb P_q,M_q,\eta_q,D,K$。用 $R$ 计同址且彼此配对的标签对数，用 $J$ 计同址但未彼此配对的标签对数，$D=NR+J$。令
$$
             \Lambda_q=\mathbb E_qD=\binom{2q}2/(V\eta_q).
$$
以下取 $\beta$ 在 $(N/12,\infty)$ 的任意固定紧区间。包含所有候选重入对，因为[有序起点](../continuity/boundary.md)至少为 $N/6$。

## 一　结论

设 $q/\sqrt V\to t\in(0,\infty)$，$\beta_L\to\beta$。写 $m=m_*(\beta)$，$a$ 为[单点纵横差](loop.md)，$c=(1-a)/N$ 是纯态的单个横轴平方均值。

* 若 $m>0$，置 $\lambda=2t^2/m^2$。以全变差计，
$$
 \mathcal L_q(R,J,K)-
  \operatorname{Pois}(c\lambda)\otimes\operatorname{Pois}(a\lambda)
                                 \otimes\mathcal L_q(K)\ \to0.        \tag{1}
$$
  此处不要求随体积增长的 $K$ 自身有极限。
* 若 $m=0$，则 $\Lambda_q\to\infty$，且
$$
       (R,J,D)/\Lambda_q\longrightarrow(1/N,0,1)
                        \quad\text{于 } L^2 .                         \tag{2}
$$

还有不需要预先知道相区的有限盒界。当 $C\log V\le q\le c_0 V$，可取常数 $C,C',c_0>0$ 使
$$
    \boxed{\quad
     \mathbb E_q\left|
       \frac{\mathbb E_q[D\mid K]}{\Lambda_q}-1
               \right|^2\le\frac{C'}q .
      \quad}                                                         \tag{3}
$$
式 (1) 的主涨落不能决定温度方向。确实在 (1) 中 $\operatorname{Var}_qD\to(N^2 c+a)\lambda>0$，但热响应只读取 (3) 的条件均值。下文不替换 $K$ 或在 $K$ 上加独立噪声。

## 二　展开总副本数时的负能量误差

写 $U=\sum_{ij}s_i\cdot s_j$ 为无向边总和，$\omega$ 是自旋先验，$Z_\beta$ 为配分。单个总次数 $k$ 的图概率为
$$
      p_q(k)=\frac1{Z_\beta M_q}
              \int\bar X^{2q}\frac{(\beta U)^k}{k!}\,d\omega .
$$
每个系数由配对非负，但 $U$ 可负。以 $p_q^*(k)$ 表示换成 $|U|$、保持分母不变的正测度。将一个子格翻转，$U$ 变为 $-U$，$\bar X$ 变为交错均值 $W_X$，故
$$
    \sum_k(p_q^*(k)-p_q(k))
              \le\langle W_X^{2q}\rangle/M_q\le C e^{-c_1 q}
                    \qquad(1\le q\le c_0V).                         \tag{4}
$$
具体地，[周期高斯支配](../continuity/endpoint.md)给 $\langle e^{u W_X}\rangle\le e^{u^2/(24\beta V)}$，于是
$\langle W_X^{2q}\rangle\le 2 q!/(6\beta V)^q$。用[同址文末](contact.md)的不同点平方项下界和 $\binom{2q}q\ge c4^q/\sqrt q$，比值至多
$$
             C\sqrt q\left(\frac N{12\beta}\right)^q e^{C q^2/V}.
$$
取 $c_0$ 充分小即得 (4)。

## 三　不加噪声的条件均方界

由[插入式 (1)](contact.md)，$\mathbb E_q[D\mid K=k]/\Lambda_q=p_{q-1}(k)/p_q(k)$，且前一测度绝对连续于后一测度。称 $p_q(k)<p_q^*(k)/2$ 的次数为坏次数，由 (4) 总概率至多 $Ce^{-c_1q}$。上述条件均值比至多 $NV$，因为 $D\le N\binom{2q}2$ 且 $\eta_q\le1$。故只要 $q\ge C\log V$，坏次数对 (3) 贡献至多 $1/q$。

其余次数上，在 $p_q^*(k)$ 的正积分中用 Cauchy 不等式，
$$
 \sum_{\rm 好}\frac{(p_{q-1}(k)-p_q(k))^2}{p_q(k)}
   \le\frac2{Z_\beta M_q}
      \int \bar X^{2q}\left(\frac{\eta_q}{\bar X^2}-1\right)^2
                        e^{\beta|U|}\,d\omega .
$$
把指数改成 $e^{\beta U}$ 后由[逆矩式 (7)](contact.md)至多为 $4/(2q-3)$。剩余用 $(x-1)^2\le2x^2+2$，再对子格翻转，按 (4) 的交错矩界在 $q,q-2$ 处控制。$q-2$ 项的额外倍率 $\eta_q^2 M_{q-2}/M_q=\eta_q/\eta_{q-1}$ 一致有界。这证明 (3)。特别对任意固定 $r$，$p_q$ 与 $p_{q-r}$ 的全变差距离为 $O_r(q^{-1/2})$。

## 四　同址的阶乘矩

以下回到 $q/\sqrt V\to t$。令 $L_0=R+J$，下降阶乘为 $(x)_k$。取固定 $r\ge p\ge0$，选择有序的 $r$ 对互不重复的标签对，要求各对同址，并要求前 $p$ 对彼此配对（即每对内部相接）。允许不同对共用标签，所得数为 $(R)_p(L_0-p)_{r-p}$，在 $R<p$ 时取零。对任意 $|f|\le1$，一致有
$$
  \frac{\mathbb E_q[(R)_p(L_0-p)_{r-p} f(K)]}{\Lambda_q^r}
          =c^p(a+c)^{r-p}\mathbb E_q f(K)+o(1).                     \tag{5}
$$

先处理各对没有共用标签的部分。写 $Q_Y=V^{-1}\sum_iY_i^2$，$Q_X,Q_Z$ 同理。将前 $p$ 对改为 $Y$ 标签，后面的仍为 $X$。对任何自旋多项式 $F$ 记
$$
    [F]_f=Z_\beta^{-1}\int F\sum_k f(k)(\beta U)^k/k!\,d\omega .
$$
所有选中的 $Y$ 对都内部相接时，颜色改动不改图权。暂时还允许它们互相错接，于是这一部分在放宽条件后为
$$
      \frac{(2q)_{2r}}{2^r V^r M_q}
              [\bar X^{2q-2r} Q_Y^p Q_X^{r-p}]_f .                  \tag{6}
$$
若 $p\ge2$，把其中一对单独改为 $Z$，则该对必内部相接。由各阶图权非负及并集界，错接对方括号造成的绝对误差至多
$$
      p\left\langle
        \bar X^{2q-2r}(Q_Y-Q_Z)Q_Y^{p-1} Q_X^{r-p}\right\rangle .
$$
$p=0,1$ 无此误差。

按 $\bar X^{2(q-r)}$ 倾斜的自旋律中，$(Q_X,Q_Y,Q_Z)$ 依概率趋于 $(a+c,c,c)$。理由如下。由不同点下界，$M_{q-r}\ge e^{-o(V)}$。原律下全盒经验态离开零场平移不变 Gibbs 态集合的任意固定邻域概率体积指数小。这里可只用有限多个连续局部测试分离闭的坏集与紧凸 Gibbs 态集，逐个测试用压强方向导数及指数 Markov 界，见[小场压强](recolor.md)式 (3) 的证明。故倾斜后任意经验态极限仍在该集合。又由[层次比极限](contact.md)式 (4)，倾斜后 $\langle\bar X^2\rangle_{q-r}\to m^2$，极限中达到最大绝对投影。用[球面分类](../continuity/sphere.md)，有序时只剩 $\pm X$ 两个方向，失序时原本就唯一。上述三个坐标在允许的态上取相同值，故得所述集中。

因此错接代价为 $o(M_{q-r})$。在 (6) 中也可将 $Q$ 多项式换成其极限值，误差在方括号内为 $o(M_{q-r})$，一致于 $f$。确实 $U\ge0$ 部分用绝对值和及集中，$U<0$ 的部分用有界性及 (4) 的交错矩界。最后
$$
   [\bar X^{2q-2r}]_f=M_{q-r}\mathbb E_{q-r} f(K),\qquad
   M_{q-r}\eta_q^r/M_q=1+O_r(1/q)
$$
由矩对数凸及[式 (5)](contact.md)。联同第三节给出 (5) 的主项。

再看共用标签的项。把选中的不同标签当作顶点，每个同址要求当作一条边。若有 $b$ 个顶点和 $j$ 个连通分支，则 $b>2j$。放掉配对限制和 $f$，用每个分支的位置平均绝对值至多一，总量至多
$$
     C_r q^b V^{j-b}\langle|\bar X|^{2q-b}\rangle/M_q
         \le C'_r q^b V^{j-b}\eta_q^{-b/2}.
$$
最后一步奇数 $b$ 用相邻偶次矩的几何平均。除以 $\Lambda_q^r$ 后至多为 $C_{r,t}V^{j-b/2}\eta_q^{r-b/2}=o(1)$。故 (5) 成立。

## 五　由矩到联合律

因为 $L_0=R+J$，按剩下的对中还有多少对内部相接作二项反演，(5) 给出
$$
 \Lambda_q^{-r}\mathbb E_q[(R)_p(J)_{r-p} f(K)]
       = c^p a^{r-p}\mathbb E_q f(K)+o(1).
$$
有序时 $\Lambda_q\to\lambda$。阶乘矩给两独立泊松极限，且对任意随盒变化的次数集合 $E_L$ 取 $f=\mathbf1_{E_L}$，沿 $\Pr_q(K\in E_L)$ 收敛的子列，都得到相同极限律乘该极限概率。这里可先用一阶矩紧性，再用高一阶矩传递各矩，泊松律由矩唯一确定。故每个固定计数对上的误差对 $E_L$ 一致趋零，再由紧性截去大计数，得 (1) 的全变差结论。失序时 $a=0,\ c=1/N,\ \Lambda_q\to\infty$，取一、二阶即得 (2)。

特别，在有序点连“是否完全没有同址对”也与任意有界总次数测试渐近独立。温度导数用的是未截断的 $K-\mathbb E_q K$。由 (3) 可得归一化协方差至多 $C\sqrt{\operatorname{Var}_q K/q}$，尚未判定该小条件偏差与 $K$ 的相关方向。
