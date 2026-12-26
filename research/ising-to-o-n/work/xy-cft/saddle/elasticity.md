# 正场的相对斜率与第二层外的任意接线

**有限图定理，研究推导待复核。** 任意有限图上的零场铁磁 XY，边权 $\exp(J_{ij}\cos(\theta_i-\theta_j))$，用 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$。第一步给任意非负实场下沿同一射线的相对纵向响应一个下界。把它用在固定一点后的外场，即可对三维最近邻模型[两步补偿](return.md)取消周围的能量条件。

## 相对纵向响应

固定非负表 $h,g$，记 $H=\sum_i h_i$，
$$
          Z(t)=\mathbb E_0 e^{t X_h},\qquad M(t)=\mathbb E_{t h}X_g,
          \qquad X_h=\sum_i h_i X_i .
$$
在 $M(1)>0$ 时置 $b=M'(1)/M(1)$。由整体转动与纵横比较，$0\le b\le1$。有
$$
 \boxed{\qquad
 b\ \ge\ \int_0^1\frac{Z(t)^2 M(t)}{Z(1)^2\,tM(1)}\,dt
 \ \ge\ \int_0^1\frac{I_0(tH)^2}
 {I_0(H)^2\big[1-\frac{1-b}{2}(1-t^2)\big]}\,dt .
 \qquad}                                                          \tag{1}
$$
零点读连续极限。特别地 $b$ 有只依赖于场的总量的正下界，允许源 $g$ 任意远。右端对 $b$ 不增，记其与 $b$ 相等时的解为 $B(H)$，则 $b\ge B(H)$。在大 $H$ 下 $B(H)\sim1/(2H)$，与把所有受场点完全锁定为一个自旋时的单点斜率首项一致。

### 用全部端点数作一次条件化

取[两次独立配对 (2)](../../lee/partner.md#两次独立配对)。先在 $h$ 场之外另加一组标号为 $g$ 的强度 $\epsilon g$ 的场。只保留恰有一枚 $g$ 标签的样本，标为 $\alpha$，并把 $\epsilon$ 送到零。此条件极限的权正比于两份配分乘一枚 $X_g+X'_g$ 的插入，按正的边重数展开归一。设 $N$ 为其它场腿数，逐条仍区分标签。$N$ 是正奇数，并有
$$
         \mathbb E t^N=\frac{Z(t)^2 M(t)}{Z(1)^2 M(1)}.
$$
这是取 $Z(t h+\epsilon g)^2$ 中 $\epsilon$ 的一次系数之比，此处 $Z$ 的向量自变量表示相对零场的配分。固定边表后记在一套方向中与 $\alpha$ 配到的端点概率为 $p_\gamma$，则
$$
        \sum_\gamma p_\gamma=1,\qquad
                \mathbb E\sum_\gamma p_\gamma^2=b .
$$
第二式即两套方向选中同一枚标签的概率。具体地，同时给 $\alpha,\gamma$ 插入两套方向号，展开后两处读数分别是 $X_g-X'_g$ 与 $X_h-X'_h$。相乘取均值为 $2\operatorname{Cov}_{h}(X_g,X_h)$，除以单个根的 $2M(1)$ 即得。于是 $b\ge \mathbb E(1/N)$，积分给出 (1) 第一式。这里先在每张重数表上用 Cauchy，保留了端点总数的倒数。

### 两个比值

固定所有自旋的相对角，$X_h$ 只剩一个均匀转角上的长为 $R=|\sum h_i z_i|$ 的投影，$R\le H$。故 $Z(t)=\mathbb E_0 I_0(tR)$。对 $0\le t\le1$，$I_0(tR)/I_0(R)$ 随 $R$ 不增，因为 $R I_1(R)/I_0(R)$ 不减。因而 $Z(t)/Z(1)\ge I_0(tH)/I_0(H)$。

另由[平面两荷源的端点铅笔](../../non-gaussianity/fock/mass.md#端点的径向导数)，有概率律 $\nu$ 支于 $[0,1]$，满足
$$
           \frac{M(t)}{t M(1)}
                     =\int\frac{d\nu(r)}{1-r(1-t^2)},\qquad
                   \int r\,d\nu(r)=\frac{1-b}{2}.
$$
具体地，添一枚固定到实轴的点，用 $h_i$ 作边强，把其平方半径取为 $t^2$。该点到 $g$ 的带半径二点恰是 $t M(t)$。铅笔中每项是 $c t^2$ 或 $c t^2/(t^2+a)$，$c\ge0,a>0$。以各项在一处的值归一，取 $r=0$ 或 $r=1/(1+a)$，再取弱极限，便有第一式于 $t>0$。在一处微分给第二式。用 Jensen 完成 (1)。

为说明首项，取 $y=H(1-t)$。在 $t\ge1/2$ 上，$I_0(tH)^2/I_0(H)^2$ 受 $C e^{-2y}$ 支配，固定 $y$ 时趋于 $e^{-2y}$，由积分表示在零角邻域换元 $\theta\sqrt H$ 即得。其余 $t$ 的积分指数小。分母方括号在 $[1/2,1]$，固定 $y$ 时一致趋一。故 (1) 最后一项乘 $H$ 后趋于 $1/2$。单点斜率 $H r'(H)/r(H)$ 的同一首项也可用 $r'=\operatorname{Var}_{H} X$ 后作上述零角换元得到。

## 三维格点作为起点

恢复零外场任意有限铁磁 XY 图。只对 $u$ 支撑上的每个点 $x$ 作如下限制之一。
$$
         \sum_{j}J_{xj}\le 2.74
        \quad\text{或}\quad
         \deg x\le6,\qquad \max_j J_{xj}\le12/25 .                \tag{2}
$$
所有其余边任意，包括邻点间以及向外的边。则[正二次响应](branch.md)在第二层成立。准确地，取下面构造的非负 $p_x$，它只支在从 $x$ 经两步不立即折返可达的点上。对任意非负 $g$ 和到 $x$ 图距离至少二的非负 $v$，
$$
          G(x,v)\le G(p_x,v),\qquad G(p_x,g)\le2G(x,g).              \tag{3}
$$
因此取 $w=\sum u_x p_x$ 即可。由[转移谱给出的温区](../mirror/temperature.md)，这包含 $\beta_\chi$ 三维格点处起步，即便给所有邻点作任意接线，只要未改变该点的出边并按两步可达的集合取面。在第一层邻点间有边时，该集合也可能含第一层的点。

### 从斜率到账面系数

使用[第二层的回返记号](return.md)。只改变归一化常数中的 $\delta_x$。先用 $H=\sum_j J_{xj}$，记
$$
       \sigma=
       \begin{cases}
          3/10,&H\le2.74,\\
          287/1000,&2.74<H\le2.84,\\
          7/25,&2.84<H\le2.88 .
       \end{cases}
$$
按下节的有理界有 $B(H)\ge\sigma$。固定 $x$ 为实轴，余图用 $h_j=J_{xj}$，则 $M(1)=G(x,v)$。固定 $x$ 后的横向和纵向核之和为 $G(i,j)-G(i,x)G(x,j)$，故
$$
     \sum_j T_{xj}G(j,v)-m_x G(x,v)
              =\tfrac12\big(M(1)+M'(1)\big)
              \ge \tfrac{1+\sigma}{2}G(x,v).
$$
在 $M(1)=0$ 时所需的下界直接成立。因此[回到起点的项](return.md#回到起点的项)中可取 $\delta_x=(1+\sigma)/2$。

还要把[两次局部比较 (4)](return.md#两次局部比较)第一式中的 $13/10$ 换成 $1+\sigma$。只需处理 $H>2.74$。此时每条正边的 $t=J_{xb}/2$ 都在 $(0.17,0.24]$，若 $H>2.84$ 则在 $(0.22,0.24]$，因为其它至多五条边。令 $r=I_1(2t)/I_0(2t)$。用 $I_2(2t)/I_1(2t)\le t/2$ 和 $r\ge t/(1+t^2/2)$ 有
$$
      1-t/k=t\big(r-I_2(2t)/I_1(2t)\big)\ge 9t^2/20 .
$$
在原记号 $m_b=n+t\tau$ 下，
$$
 \frac{t a_b l_b}{k}
     =a_b\left[1+m_b-(1+n)(1-t/k)\right]
     \le\frac{625}{481}\left(1-\frac{9t^2}{20\cdot1.24}\right).
$$
代入 $0.17$ 与 $0.22$ 分别小于 $1.287$ 与 $1.28$。现在取
$$
     p_x=Q\delta^{(x)}/\max(1,\delta_x+e_x).
$$
因为 $1+\sigma+2e_x=2(\delta_x+e_x)$，得到 (3)。

### 有理算术

令 $\Phi(H,b)$ 为 (1) 最后一项，对两个自变量均不增。在 $(2.74,0.30),(2.84,0.287),(2.88,0.28)$ 处的下界分别为 $0.304156,0.288251,0.282400$。以下只取 $I_0$ 的前十三项，分母另加从第十四项起的几何尾界。分母方括号的倒数用前十一项上升幂和。所有被积项非负，对每项展开后积分。

```python
from fractions import Fraction as F
from math import comb, factorial

def integral(n, m):
    return sum(F((-1)**j * comb(m, j), 2*(n+j)+1) for j in range(m+1))

for k, b, c in [(274, 300, 304156), (284, 287, 288251), (288, 280, 282400)]:
    H, r = F(k, 100), (1-F(b, 1000))/2
    s = [(H*H/4)**n/factorial(n)**2 for n in range(14)]
    d = sum(s[:-1]) + s[-1]/(1-H*H/(4*14**2))
    a = sum(s[i]*s[j]*r**m*integral(i+j, m)
            for i in range(13) for j in range(13) for m in range(11))
    assert a > F(c, 10**6)*d**2
```

式 (3) 只转移两步，沿长区间重复使用时的常数仍待控制。
