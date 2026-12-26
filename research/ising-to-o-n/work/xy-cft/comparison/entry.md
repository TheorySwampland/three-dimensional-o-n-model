# 从柱曲率纪录到一枚弱场根

**原格推导，待复核。** 三维零场最近邻铁磁 XY 取自由态的磁化率端点 $\beta_\chi$。假设[非零全格距磁极限 W](../normalization.md)。记 $Q_r(z)=z+[-r,r]^3\cap\mathbb Z^3$，$Q_r=Q_r(0)$，$a_r^2=g_r=G_\infty(0,re_1)$ 为全格无场复点积。以下先不用柱曲率界 H。要点是以同一组正场作为**全部允许的终点**，保留从外端出发又回外端的路，才能控制从横向核退到普通点积的费用。

## 一枚弱场根

取固定大整数 $L\ge 10$。在有限原格删弱图中，要求 $Q_{Ls}(z)$ 完整，$x$ 和非负纵场 $h$ 的支撑均在此盒之外。记
$$
    K_h(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_h,\qquad
    m_h(i)=\langle\cos\theta_i\rangle_h,\qquad
    G(i,j)=2K_0(i,j),\qquad F_{z,s}=\operatorname{unif} Q_{3s}(z).
$$
$\mu_{xh,h}$ 是从 $x$ 到全部场端的[真实横路](../arm/vacuum.md#记号与抽路)，总量 $K_h(x,h)=m_h(x)$。设 $A(s)$ 为下式在上述图上的最小常数，
$$
 \boxed{\quad
    g_s\,\mu_{xh,h}\{\pi\cap Q_s(z)\ne\varnothing\}
                \le A(s)\, f\,G(x,F_{z,s}),
    \qquad
    \max_{i\in Q_{3s}(z)} m_h(i)\le f\le a_s,\quad f>0 .
 \quad}                                                            \tag{1}
$$
允许只在 $f\le\rho a_s$ 下检验，$\rho>0$ 任意预定。若 $\sup_s A(s)<\infty$，则 H 成立。这里的 $\mu$ 不归一。特别地，已知根到场的磁化本身很小不能代替 (1)。

## 无界纪录的真实路

假设有[标准柱](../../os/vector/twist.md#把三维环带压到一个标准柱体)曲率无界纪录。固定 $0<\varepsilon<1/2$，取
$$
    T=\mathcal T_R=\max_{k\le R}\mathcal T_k\to\infty,\quad
    J=T^{1/3},\quad j=\lfloor R/J\rfloor,\quad
    r=\lfloor R/32\rfloor,\quad s=\lfloor R/J^{1+\varepsilon}\rfloor .
$$
由 $T\lesssim R$，有 $s\to\infty$。下证
$$
                 A(s)\ \ge\ c_L(a_s/a_j)^2
                           \ \gtrsim_{L,\varepsilon}
                                        J^{\varepsilon\Delta}.      \tag{2}
$$
最后用了 $a_l$ 的正规变化和 $1/2<\Delta<3/4$。以下常数可依赖 $L$ 和 $\varepsilon$。

在 $\Omega=Q_{4r}\setminus Q_r$ 上两端全钉正，删去固定点后由外端和内端分别传入普通纵场 $u,v$，每条越界键贡献 $\beta_\chi$，$h=u+v$。由[柱端分片 (4)–(5)](../column/annulus.md#一次求和给-h)，有
$$
                       K_h(u,v)\ge cT .
$$
实际使用的是该处的第一条几何比较，将原柱的一端盖以有界多片，逐片扩大为半径 $r$ 的硬内盒，另一端扩大为四倍盒外，不需任何单根上界。

在 $3r/2\le |i|_\infty\le 3r$ 的整带有
$$
                  m_h(i)\le f=C_* a_j=o(a_s).                    \tag{3}
$$
确实取 $n=\lfloor r/20\rfloor$，围住 $i$ 的 $5n$ 盒无场。全正边界上盖及[给内盒加一份齐次场 (6)](../column/projection.md#用有限场改善单臂)给
$$
   m_h(i)\le W_{5n}\le M(h_j)+C T/(n^3 h_j),\qquad
                        h_j=1/(j^3 a_j).
$$
第一项由[齐次场上界](../surplus/selection.md)至多 $C a_j$，第二项用 $T(j/n)^3\le C$。$C_*$ 固定后，$f/a_s\to0$。

记 $\mu=\mu_{uh,h}$，即起点权取 $u$，终点权取 $h$。任何从 $u$ 到 $v$ 的路都要进入 $Q_{3r}$。包括回到 $u$ 的路，有
$$
               cT\le \mu\{\pi\cap Q_{3r}\ne\varnothing\}\le CT .
                                                                    \tag{4}
$$
为证上界，在 $D=\Omega\cap Q_{3r}$ 加 $w=b\mathbf 1_D$。由[逐路截断](../screen/ground.md#只对横向曲率逐路截断)，对原来的终点表 $h$ 有
$$
       \limsup_{b\to\infty} K_{h+w}(u,h)
                           \le\mu\{\pi\cap Q_{3r}=\varnothing\}.
$$
另一方面，由 Ward、磁化单调性及[横向单调性](../../lee/response.md#正场与分离源)，
$$
 \begin{aligned}
       K_h(u,h)-K_{h+w}(u,h)
        &=m_h(u)-m_{h+w}(u)+K_{h+w}(u,w)\\
        &\le K_{u+w}(u,w)\le CT .
 \end{aligned}
$$
末步将 $D$ 以有界多座半径 $\lfloor r/10\rfloor$ 的盒覆盖，逐片用[两端分片](../../lee/series.md#串联与分片)、[相位增边](../../lee/phase/rayleigh.md#任意偏移的比较)，补内洞再把两端扩大到本盒与四倍盒外。每份至多为对应标准柱曲率的六倍，半径不超过 $R$。这也说明只须对到达中间带的路计费。

## 选择一圈中心

令 $l=(L+4)s$。对 $0\le k\le k_{\max}=\lfloor r/(8l)\rfloor$，取
$$
 \begin{aligned}
    \mathcal Z_k&=\{z\in s\mathbb Z^3: 2r-kl\le |z|_\infty
                                            \le 5r/2+kl\},\\
     Y_k&=\sum_{z\in\mathcal Z_k}
                     \mu\{\pi\cap Q_s(z)\ne\varnothing\}.
 \end{aligned}
$$
所有 $Q_{(L+1)s}(z)$ 均在 (3) 的带内。每条 $u$ 至 $v$ 的路至少走过 $c r/s$ 座初始小盒，这只需取中间分隔层上径向分量相距 $4s$ 的点再就近取中心。由 (4)，
$$
              c (r/s)T\le Y_0\le Y_{k_{\max}}\le C(r/s)^3 T .
$$
因为 $k_{\max}\asymp_L r/s\to\infty$，存在 $k<k_{\max}$ 使 $Y_{k+1}\le2Y_k$。固定 $\mathcal Z=\mathcal Z_k$。每座放大盒由下一级中心的 $s$ 盒盖住，同一小盒至多用于 $C_L$ 座放大盒，故
$$
       \sum_{z\in\mathcal Z}
          \mu\{\pi\cap Q_{(L+1)s}(z)\ne\varnothing\}
                                      \le C_L Y_k .                \tag{5}
$$
选择 $k$ 只看图和路的测度，不看本次样本。

## 首入后撤掉纵场

对每个 $z$，先读从 $u$ 出发到 $Q_{(L+1)s}(z)$ 的首次入口 $y$，不读本次停留。记未含后段的前缀权为 $d\alpha_z$，余振幅为 $p$，所有余图读数带其实际振幅。此时 $\mu$ 的前缀边缘为 $M\,d\alpha_z$，其中 $M=K_{p,h}(y,h)=m_h^p(y)$。将 $p$ 吸入边和场，$Q_{Ls}(z)$ 仍完整，根 $y$ 在其外。$y$ 和 $F=F_{z,s}$ 上的读数因子均为一。余场磁化不增，故可用同一 $f$ 作 (1) 的上盖。按[带场与撤场比较](../column/front.md#首入以后)，
$$
                      G^p(y,F)\le 2K_{p,h}(y,F)+M f .             \tag{6}
$$
第一项可把同一前缀接到 $F$，所用场仍是 $h$。因此
$$
      \int K_{p,h}(y,F)\,d\alpha_z=K_h(u,F)
                                 \le K_h(h,F)=m_h(F)\le f .
$$
等号只需 $F$ 在放大盒内，任何从 $u$ 到 $F$ 的路都有该次首入。第二项中的 $M$ 是全部终点的余程权，正好在 (5) 计过。

将 (1) 用于每个首入后的图，再按 $d\alpha_z$ 积分、对 $z$ 求和。命中小盒的部分重拼后在左侧恰为 $g_s Y_k$。由 (5)–(6)，
$$
 \begin{aligned}
            g_s Y_k
          &\le A(s) f^2[2|\mathcal Z|+C_LY_k]\\
          &\le C_L A(s) f^2 Y_k
                      \Big[1+\frac{(r/s)^2}{T}\Big] .
 \end{aligned}
$$
括号中的第二项为 $O(J^{-1+2\varepsilon})$。用 (3) 即证 (2)，故 (1) 的统一上界排除 H 失效。证明只需要 $s$ 足够大时的 (1)，甚至允许其中的 $f/a_s$ 取一列趋零的上盖。

## 与全格距磁场相接

[所有小盒的首次接近 (1)](../twoleg/grid.md#到全部正场的单根估计)正是上面所用的 (1)，只要求 W。它以原场二点的损失控制停止时刻，每个小盒只取一份前缀，未用 H。[这里的无界纪录](#无界纪录的真实路)只在 (3) 另用 W 下的齐次磁化上界。故取该文的固定 $L$ 即得
$$
                         \boxed{\quad \mathrm W\Longrightarrow
                                       \mathrm H .\quad}
$$
再用[加柱曲率后的硬端比较 (15)](../twoleg/grid.md#加柱曲率后返回硬端)和[单根等价](../screening/single.md)，得到 U。这个顺序不能把最后一步用到的一臂上界提前用于 (1)。这里的结论是以 W 为前提的研究推导，尚待复核。
