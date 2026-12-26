# 三、四分量的两团同号磁窗双边比较

**研究推导，待复核。** 沿用[单端下界](sphere.md)的格点、选态、记号与二进近纪录条件。取 $2\le N\le4$。固定 $\rho\in(3/2,3)$、$C_*<\infty$，在 $r,s,R$ 三个充分大的二进半径有 $B(n)\le C_* b_n$。两团相距 $R$，各宽 $r,s$，均小于 $R$ 的充分小固定比例，两个宽度的比值任意。

中心分别在 $0,Re_1$，概率窗 $f,g$ 支在各自三倍盒上，密度分别至多 $C r^{-3},C s^{-3}$，在各自 $5/2$ 倍盒上至少为 $c r^{-3},c s^{-3}$。则
$$
       \boxed{\qquad
       \big\langle Z(g)^2\overline{Z(f)}^{\,2}\big\rangle
                      \asymp \frac{b_R^2}{d_r d_s}.
       \qquad}                                                       \tag{1}
$$
上界只需密度上界，下界只需密度下界。下界见[两团独立缩放](two.md#两团独立缩放)。上界使用[平面角内积 (4)](angle.md#两枚同号腿作中介)，以下证明其余步骤适用于任意固定有限 $N\ge2$。

## 同一对点上同时保留两个四点

设 $U,H$ 为一集合上的对称非负核，满足
$$
             V(i,j)\le L\big(V(i,k)+V(j,k)\big)
                  \qquad(V=U,H)
$$
对所有 $i,j,k$ 成立，对角元不必为零。对同一概率律独立抽 $i,j$，则
$$
             \mathbb E[U(i,j)H(i,j)]\gtrsim_L
                    \mathbb E U(i,j)\,\mathbb E H(i,j).             \tag{2}
$$
事实上任取四个标签 $i,j,k,l$，设 $u=U(i,j)>0$，$h=H(k,l)>0$。将 $U$ 小于 $\delta u$ 的标签对连边，其中 $\delta>0$ 只依赖 $L$ 且充分小。这张四顶点图中 $i,j$ 不能连通，否则至多三步即得 $u\le (L+2L^2)\delta u$，取 $L\ge1$。所有异分支标签对都满足 $U\ge\delta u$。它们把 $k,l$ 用至多两步连接，故其中一对有 $H\ge h/(2L)$。于是六对的 $UH$ 之和至少为 $\delta uh/(2L)$。取四次独立平均即得 (2)，即使位置重复也成立。

## 一枚真二荷控制一个普通双窗

固定正端 $P=x+x'$，允许重合，在原点附近的 $C_1r$ 盒内设 $G(x-i)\asymp A$，其中 $A=a_R$，$C_1$ 为稍后确定的固定常数。近端半径记为 $r$，$a=a_r,b=b_r$。写
$$
              U(i,j)=C(P-i-j),\qquad K_y=U(y,y).
$$
则对任意支在 $Q_{3r}$ 的概率窗 $f_i\le C r^{-3}$ 有
$$
       \boxed{\qquad
              \sum_{i,j} f_i f_j U(i,j)
                   \lesssim \frac{\max_{y\in Q_{C_1 r}} K_y}{d_r}.
       \qquad}                                                      \tag{3}
$$
这里不要求 $x'$ 有任何额外的二点下界。

先固定 $y\in Q_{6r}$。取[有限个轴点的小盒之并](sphere.md#选取三条远近边)所给的 $r$ 壳，平移到 $y$，记为 $E$，并加入 $y+r e_1+Q_{\lfloor\delta r\rfloor}$，$\delta$ 为充分小的固定常数。于是 $|E|\asymp r^3$，且在 $E$ 上有
$$
 \begin{gathered}
     G(y-i)\asymp a,\qquad H(i,j):=C(2y-i-j)\lesssim ab,\\
                   \mathbb E_{i,j\in E} H(i,j)\gtrsim ab .
 \end{gathered}
$$
这里及以下平均独立均匀。第一式用[轴向反射差与三点上界 (7)](../../large-charge/endpointspread.md#辅助半径)，第二行正是[二荷纪录处四盒下界 (2)](../../non-gaussianity/twoplane/regular.md#只用带标签交换取得四盒差)的取样。取 $C_1$ 足够大覆盖全部这样的 $E$。

设 $M=\mathbb E_{i,j\in E} U(i,j)$。在背景 $x'$ 上对另四枚标签 $x,-i,-j,-k$ 用[四标签三角](../../large-charge/labelexchange.md#三角不等式)，得
$$
         \sqrt{U(i,j)G(x-k)}
          \le \sqrt{U(i,k)G(x-j)}+\sqrt{U(j,k)G(x-i)} .
$$
对 $H$ 用同一点 $y$ 作两根正腿。由各自的二点可比，(2) 适用，所以
$$
                  \mathbb E_{i,j\in E} U(i,j)H(i,j)\gtrsim M ab .
$$
取 $Q=2y,T=i+j,S=k+l$，四枚位置在 $E$ 上独立均匀。由[平面角内积 (4)](angle.md#两枚同号腿作中介)，
$$
     (M ab)^2\lesssim K_y\,\mathbb E
                  \big[C(T-S) C(P+Q-T-S)\big].                       \tag{4}
$$
对第二个磁矩同时抽出 $P$ 的两枚指定正腿，见[共同交换 (1)](groups.md#共同交换)。得
$$
       C(P+Q-T-S)\lesssim
           \sum_{\{p,q\}\sqcup\{u,v\}=\{i,j,k,l\}} U(p,q)H(u,v)
           \lesssim ab\sum_{p\in\{i,j,k,l\}}\varphi(p),
       \qquad
       \varphi(p)=\mathbb E_{z\in E}U(p,z).
$$
最后一步再次在 $U$ 的三角式上对中间点取平均。这样即使 $U$ 恰好用到下一次估计中的一条短边，也只保留该边的一个端点。确实，$C(T-S)$ 至多为常数乘
$$
                 G(i-k)G(j-l)+G(i-l)G(j-k).
$$
固定任一枚位置，对其余三枚取平均，至多为 $C a^2$，由盒内二点和及[纪录处普通增长 (1)](../../non-gaussianity/twoplane/regular.md#结论)。故 (4) 右侧至多为 $C K_y M a^3 b$，得到
$$
                         M\lesssim K_y a/b .
$$

这已控制任一中心 $z\in Q_{4r}$ 的 $\lfloor\delta r\rfloor$ 小盒内两次独立均匀平均，只须取 $y=z-r e_1$。对 $Q_{3r}$ 取固定有限个这样的盒覆盖，保证相邻盒有固定比例的交集并且相邻关系连通。两点分居不同小盒时，沿连接它们的盒链，在各相邻交集上取独立均匀中间点，逐段用 $U$ 的三角式。每段两个位置的联合律由同一小盒的两次独立均匀律乘常数控制。盒数固定，累积常数一致。原窗由大盒均匀律乘固定常数支配，这证明 (3)。

## 两端分别缩放

在第一团应用 (3)，选其 $y$ 时，上界中的最大值可能依赖第二团的两枚位置。为保留另一端的平均，使用证明中给出的更精确形式
$$
                   \sum f_i f_j U(i,j)
                        \lesssim d_r^{-1}\sum_{\nu=1}^m K_{y_\nu},
$$
其中 $y_\nu$ 是固定覆盖选出的有限个点，与远端无关。再对每个 $y_\nu$ 将 $P$ 换成 $2y_\nu$，共轭后在第二团使用 (3)。两次所需的远端普通二点均与 $A$ 可比，因 $r,s$ 是 $R$ 的充分小固定比例并可用轴点邻域反射差。最后留下的全部真二荷二点至多为 $C b_R^2$，由轴值上界和纪录处固定倍率比较。这即给出 (1) 的上界。
