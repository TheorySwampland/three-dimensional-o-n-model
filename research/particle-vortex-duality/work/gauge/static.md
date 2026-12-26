# 以有限横截面上的静态谱底恢复齐次带荷质量

**研究推导，待复核。** 在[任一给定热端点](../current/unique.md#结论) $t$ 的连续点词空间上工作。$s\pm$ 表从相应方向取得的目标端点，起点 $t$ 的侧别固定。记 $m_b(t)$ 为原点荷指数率。以下不要求它为正，不要求中性隙、质量壳孤立或压强可微。热力学与格距极限均先完成。

## 两种次序

对任一有界紧支实空间表 $u$，沿时间方向插入静态质量平方变化。用 $-T/(2e)$ 的原中心，再扣除起点真空均值，得
$$
    X_t(u,l)=-\frac1{2e}
       (T-\mathbb E_{t,0}T)(\mathbf1_{(0,l)}\otimes u).
$$
在各扇区用 $e^{X_t(u,l)}$ 对应的板 $e^{-l H_b(u)}$，令
$$
             E_b(u)=\inf\sigma H_b(u),\qquad
             M_{b,t}(u)=E_b(u)-E_0(u).
$$
[固定横截面的半群](tube.md#在有限横截面中降低带荷率)也适用于有符号 $u$，只需压强在实紧段上有限。改变中心给每个 $E_b$ 加同一个线性项，不影响差。$E_b(u)$ 对空间表是凹的，且
$$
 \begin{gathered}
    0\le M_{b,t}(u)\le m_b(t),\qquad
    u\le v\ \Longrightarrow\ M_{b,t}(u)\ge M_{b,t}(v),\\
    u\le0\ \Longrightarrow\ M_{b,t}(u)=m_b(t).
 \end{gathered}                                                      \tag{1}
$$
令 $B_W=[-W,W]^2$。对 $s>t$ 有
$$
 \boxed{\quad
       \lim_{W\to\infty} M_{b,t}((s-t)\mathbf1_{B_W})
            =\inf_{0\le u\le s-t} M_{b,t}(u)=m_b(s-).
 \quad}                                                             \tag{2}
$$
下确界仍用有界紧支实空间表。对 $s<t$，相同静态极限恒为 $m_b(t)$。换成先作三维[有界域耗尽](fill.md#中性点组)，再对点荷测轴率，则 $s<t$ 得 $m_b(s+)$。若此量大于 $m_b(t)$，两种次序确实不同。例如保留有序起点，目标取深 Higgs 窗。

## 谱底的正读法

对一份纯点词 $v$，总荷按所在扇区为 $b$ 计，正侧留好固定余量。记
$$
 F_v(u,l)=(v,e^{-lH_b(u)}v),\qquad
 Z(u,l)=(\Omega,e^{-lH_0(u)}\Omega).
$$
则
$$
   E_b(u)=\inf_v\left(-\lim_{l\to\infty}l^{-1}\log F_v(u,l)\right),
       \qquad E_0(u)=-\lim_{l\to\infty}l^{-1}\log Z(u,l).          \tag{3}
$$
每个极限是相应向量的能量谱下端。对纯点词乘任意有限组热磁通相位，实积分取模可用原纯点词上控，因此谱下端不会比该下确界低。有相位的词张成稠密，得第一式。$F_v/Z$ 是同一真空分母下改权后的反射点表，按质量序至多为一份齐次上界下的同表。由[分离点上界](../bound/chess.md#结论)，它在 $l\to\infty$ 时有界。这也给中性真空公式，证明 $E_b\ge E_0$。空点词与原有纯点词的定义相容。

对于给定 $l$ 的 $F_v$，各静态读数在同一正配分下都是实指数，故用 Hölder 得负对数凹。取极限再取下确界，得到 $E_b$ 凹。$F_v/Z$ 随 $u$ 逐点不减，故 $M_{b,t}$ 随 $u$ 不增。若 $t+u\le s$ 且 $s>t$，同一配分比还可用 $s-$ 齐次律上控。先把上端留一点余量，在目标质量从下方逼近 $s$ 时同时将 $u$ 向下截断，固定板上的改权连续。由[每个纯点词都能检测谱底](../current/visible.md#点词与谱底)，
$$
                         M_{b,t}(u)\ge m_b(s-).                     \tag{4}
$$

## 两个上界

先证 $M_{b,t}(u)\le m_b(t)$。将距镜面一的点词 $v_y$ 在横向移到 $y$，对固定 $l>0$ 有
$$
                F_{v_y}(u,l)\longrightarrow
                            Z(u,l) S_{b,t}(l+2)\quad(|y|\to\infty).
$$
这是[中性表聚类](../mass/addition.md#中性表聚类)，因为点及其反像组成整体中性表。实指数先用热场相位的有限线性组合在真空下逼近，或在相位轴用聚类后作整函数延拓。后者的共同界来自任意横位移下按实质量上推到同一齐次上界，以及固定板的真空热矩。对每个 $y$ 先用
$$
      E_b(u)\le l^{-1}\log\frac{F_{v_y}(u,l)}{F_{v_y}(u,2l)} .
$$
先送 $y$，再送 $l$，据 (3) 得 $E_b(u)\le E_0(u)+m_b(t)$。结合 $u\le0$ 时的反向单调界得 (1)。这一步允许试验向量随所选时间向横向无穷远平移。

再证 (2) 的反向。设 $u=(s-t)\mathbf1_{B_W}$，对时间 $[-A,l+A]$ 改权，$A>1$，其间距 $l$ 的点对值记作 $S_{W,A}(l)$。两端各预留固定宽 $A+1$ 的端板，在端板内部放单点和其相邻部分的热源。沿中部传播 $l-2$，反射对称给
$$
         Z(u,l+2A)\,S_{W,A}(l)
             =(\chi_{W,A},e^{-(l-2)H_b(u)}\chi_{W,A})\qquad(l>2).
$$
端点热源可通过真空板与[穿点实源](../bound/sandwich.md#实源可穿过点)逼近。由对数割线，
$$
  M_{b,t}(u)\le
       \frac1l\log\frac{S_{W,A}(l)}{S_{W,A}(2l)}
        +\frac1l\log\frac{Z(u,l+2A)}{Z(u,2l+2A)}
           -E_0(u).
$$
固定 $l,W$ 令 $A\to\infty$，后两项之和趋零。第一项的两份点值分别有递增极限，夹在 $t$ 和 $s-$ 之间。再令 $W\to\infty$，每个值都到达 $s-$ 的对应读数，因两种尺寸最终包含任意固定立方，故可用[中性点组的耗尽](fill.md#中性点组)。最后 $l\to\infty$，上界趋于 $m_b(s-)$。结合 (4) 得极限等式。$B_W$ 能装下每个紧支表，故同时是所述下确界。可改用中心平台光滑截断，只需上下两份方盒的半径都趋于无穷。

## 压强给出的面积条件

记 $\sigma$ 是起点的单侧选择，令
$$
            b_t(z)=P(t+z)-P(t)-P'_\sigma(t)z\ge0
$$
为同一[连续热压强](../diagonal/bulk.md)的切线余量。真空中心化和 Jensen 给 $E_0(u)\le0$。按[逐站压强的板界 (1)](../lattice/thermal.md#实源板的上界)，
$$
               E_0(u)\ge-\int_{\mathbb R^2} b_t(u(y))\,d^2y .
$$
确实有限层先取相应端点，压强和中心在连续极限分别由共同压强及所选一侧导数给出。对任意 $\lambda>1$，由凹性与 (1)，
$$
   E_b(u)\ge(1-1/\lambda)m_b(t)+E_0(\lambda u)/\lambda.
$$
故
$$
  \boxed{\qquad
     0\le m_b(t)-M_{b,t}(u)
        \le\inf_{\lambda>1}
                 \frac{m_b(t)+\int b_t(\lambda u)}{\lambda}.
  \qquad}                                                          \tag{5}
$$

在[有隙校准段](sensitivity.md#长点对的热剂量) $b_t(z)\le C z^2$。当 $\|u\|_2\le \sqrt{m_b(t)/C}$ 时优化 (5)，其余用 (1)，得
$$
          0\le m_b(t)-M_{b,t}(u)
                     \le 2\sqrt{C\,m_b(t)}\,\|u\|_2 .               \tag{6}
$$
与[原配平下的静态质量型](../lattice/potential.md#能量与质量参数)相比，这里估计的是已经扣除新真空底的能差。

例如从 $t+$ 出发，若 $0\le u\le\delta$ 且要使 $M_{b,t}(u)\le m_b(t)-D$，$D>0$ 固定，则
$$
       |\operatorname{supp}u|\ \ge\
                   \frac{m_b(t)}{b_t(2m_b(t)\delta/D)} .
$$
取 $\lambda=2m_b(t)/D$，用 $b_t$ 在正轴不减即可，分母为零时表示不可能实现。因为 $b_t(z)=o(z)$ 于 $z\downarrow0$，所需面积与 $\delta$ 的乘积必趋无穷。在有隙段，(6) 要求面积至少为 $D^2/(4C m_b(t)\delta^2)$。若[谱底在右侧发生跳跃](escape.md#两个不同的右极限)，取 $D$ 小于该跳幅，则 (2) 对每个小 $\delta>0$ 确实保证某一有限面积可以达到该降幅，(5) 则排除了共同的面积上界。

## 一个固定空间表的质量剂量

固定 $u\ge0$，$\alpha\mapsto M_{b,t}(\alpha u)$ 局部 Lipschitz 且不增，因其为两个处处有限凹函数之差。由 (2) 及[质量轴左连续值](escape.md#两个不同的右极限)，对任意 $0<\alpha_1<\alpha_2$，
$$
   m_b((t+\alpha_1)-)-m_b((t+\alpha_2)-)
     =\lim_{W\to\infty}\int_{\alpha_1}^{\alpha_2}
            -\partial_\alpha M_{b,t}(\alpha\mathbf1_{B_W})\,d\alpha .
$$
在正轴内部，这些绝对连续正测度弱收敛到 $-d m_b(t+\cdot)$。原子仍按先有界横截面、后送其尺寸的顺序计入。这里未声称临界处的下降已经连续。
