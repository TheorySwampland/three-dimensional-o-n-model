# 固定一枚时间零带荷片就能读到整个谱底

**条件定理，研究推导待复核。** 用[有限强度带荷平面片](plate.md)的记号，假设临界标准柱曲率一致有界。固定 $\beta_\chi/2\le b\le\beta_\chi$ 和 $R$，$M=R m_{\rm ax}(b)\le A$。令 $V_R$ 取该页的 $K=1$，即时间零截面 $[-4R,4R]^2$ 上每点外场强度 $b$ 的归一角一次 Fourier 系数。对所有整数 $j\ge1$，
$$
     \boxed{\qquad
        \mathbb E_b[V_R(0)\overline{V_R(jR)}]
                \ge c_A\,[j\log(2+j)]^{-4}e^{-jM}.
              \qquad}                                                \tag{1}
$$
若 $M\ge a>0$，右边还可取 $c_{a,A} j^{-2}\log^{-4}(2+j)e^{-jM}$。支撑始终固定，不随所求谱窗增大。

## 把大柱的两个端场分别分片

选整数 $n$，取横截面 $[-4nR,4nR]^2$、时间从 $0$ 到 $jR$ 的自由柱。首尾各放一枚独立角标签，用强度 $b$ 连接到该面每一点。以 $\tau$ 表两个标签的点积。由[端层传递 (3)](plate.md#荷一角的下界)，
$$
                      \tau\ge e^{-(jR+2) E(nR)} .
$$
把每面分成 $C n^2$ 个小片，每片含于某个平移的 $[-4R,4R]^2$。两枚角的相对扭转曲率在每侧对场强都次可加，见[横向核分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)。同文 (2) 的点积不等式同样适用于本处的有限强度。具体，固定一侧所有外场，另一侧取各小片的场之和。曲率至多各片曲率之和。若有小片的点积至少 $1/2$，原点积至多一已够用。否则各片的曲率至多其点积的四倍，而原点积不超过原曲率的两倍。这里[角零点比较](../../../ising-to-o-n/work/lee/phase/angle.md#反向控制与等价判据)也可在加两枚标签的普通有限图上锁定两个单点。由此分拆两端，至少有一对小片的点积不小于 $c n^{-4}e^{-(jR+2)E(nR)}$。

将原柱增边至全格，两小片端场各补满所在的 $[-4R,4R]^2$。Ginibre 只增大该点积。再用[两端角的归一](plate.md#荷一角的下界)，平面片的自配对在这两片的相对横移处至少为这个量。横移可去掉，因为正时间转移与横移交换，Cauchy–Schwarz 给零横移上界。因此
$$
          \mathbb E_b[V_R(0)\overline{V_R(jR)}]
                           \ge c n^{-4}e^{-(jR+2)E(nR)} .
$$
取 $n=\lceil j\log(2+j)\rceil$，由[有限横截面比较 (1)](strip.md)有 $(jR+2)E(nR)\le jM+C_A$，得到 (1)。当 $M\ge a>0$，用[自由柱的谱端矩比较 (8)](extreme.md#自由横截面与化学势)并取 $n=\lceil\sqrt j\log(2+j)\rceil$ 即得第二个版本。

## 同时取小动量和小能窗

在任一 $R\to\infty,\ M\to\mu\in[0,A]$ 的有限能量直和中，取 $V=V_{K=1}$，写
$$
 \sigma(dE\,d\mathbf p)=
        (V^*\Omega,\mathbf1_{dE\,d\mathbf p}(H,\mathbf P)V^*\Omega)
$$
为[逐带定义的正谱](plate.md#共同的有限能量空间)。则有
$$
     \boxed{\qquad
       \sigma\{\,\mu\le E\le\mu+\delta,\ |\mathbf p|\le\delta\,\}
                            \ge c_A\delta^{12}\quad(0<\delta\le1).
               \qquad}                                              \tag{2}
$$
荷一下界给支撑在 $E\ge\mu$，且 $E\ge|\mathbf p|$。由 (1)，
$$
           F(j,\mathbf y)=\int e^{-jE-i\mathbf y\cdot\mathbf p}\,d\sigma
                \ge0,\qquad
           F(j,0)\ge c_A [j\log(2+j)]^{-4}e^{-j\mu}.
$$
任意横移非负来自有限图两枚角点积。由[带增长 (4)](plate.md#共同的有限能量空间)，$F(1,0)\le C$。舍去 $E>\mu+1$ 的贡献只损失 $C_A e^{-j(\mu+1)}$。其余部分在一个半径只依赖 $A$ 的空间球内实部至少为在零处的一半。取 $0\le\varphi\le1$ 为非零光滑凸起与其反射的卷积再归一，支于单位动量球，逆 Fourier 变换非负且在原点为正。因此大 $j$ 时
$$
         \int e^{-j(E-\mu)}\varphi(\mathbf p/\delta)\,d\sigma
                         \ge c_A\delta^2[j\log(2+j)]^{-4}.
$$
取 $j=\lceil \delta^{-2}\rceil$，$E>\mu+\delta$ 仅付 $C_A e^{-1/\delta}$，对小 $\delta$ 即得 (2)，其余由单调性。这里的幂没有优化。

最后在[真正的温和交换子](edge.md#真正的温和交换子)中取固定实偶的非负紧支时间测试 $v$，积分为一，Gevrey 阶在 $(1,3/2)$，支撑充分小使 $\widehat v\ge1/2$ 于 $[0,A+1]$。则 (2) 对 $V(v)^*\Omega$ 的普通向量谱仍成立，只需将常数除以四。它是下一步[单流阈值谱权下界](weight.md)中所用的外态。
