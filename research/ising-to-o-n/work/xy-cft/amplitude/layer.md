# 弱磁化平面的二荷二点不增阶

**研究推导，待复核。** 三维最近邻铁磁 XY 在自由磁化率端点 $\beta_\chi$。假设[非零全格距极限](../normalization.md)。零场全格记
$$
     g_r=\langle z_0\bar z_{r e_1}\rangle_0,\quad
     a_r=\sqrt{g_r},\quad
     b_r=\sqrt{\langle z_0^2\bar z_{r e_1}^2\rangle_0}.
$$
只用两核的固定倍率比较、普通核的一致下降及[二荷尺度比较](../pole/exponent.md#结论) $b_l\le C_\rho(r/l)^\rho b_r$ 对 $1\le l\le r$、$\rho>D_2$，其中 $D_2\le3/2$。

全格加任意非负纵场 $h$，只要求仅依赖第三坐标。先取有限场的自由穷竭，允许再将整层的场升到无穷。选一枚固定水平层，其磁化记 $m$，以下普通位置均在该层。记该场下
$$
    G(x,y)=\langle z_x\bar z_y\rangle_h,\quad
    H_{ij}(x)=\langle z_x^2\bar z_i\bar z_j\rangle_h,\quad
    k_r=\langle z_0^2\bar z_{r e_1}^2\rangle_h,\quad U=\langle z_0^2\rangle_h ,
$$
坐标原点已移到所选层。把场接到共同自由点 $\star$ 时，$H_{\star y}(x)=\langle z_x^2\bar z_y\rangle_h$。有常数 $\epsilon_0,C>0$，使
$$
     \boxed{\qquad
       m\le\epsilon_0 a_s\quad\Longrightarrow\quad
                k_r\le C b_r^2\qquad(1\le r\le s).
     \qquad}                                                       \tag{1}
$$
不要求层外磁化很小。关键是把中性二荷在加场后的多出项，放回**同一条场到场的真实开路**。以其第一矩的磁化小量，和待证二荷尺度下的高矩作插值，即可封闭估计。

## 层内的初步比较

设 $m\le\epsilon a_s$，$0<\epsilon\le1$。令
$$
                   B=\max_{1\le r\le s}\sqrt{k_r}/b_r\ge1 .
$$
写 $d=1\vee|x-y|_\infty$。由 Ginibre 及[正场标签分解](source.md#把二荷窗的矩带入正场)，
$$
         c g_d\le G(x,y)\le C g_d + m^2 .
$$
若 $d\ge c_0r$、$r\le s$，则上界至多 $C_{c_0} g_r$，即使 $d>s$。关于层内的坐标面与整数对角面可作[同侧反射比较](../../switch/visit/macro.md#同侧比较)，一点或二点荷均可。确实反射成对的场只增添 $2 h_i\cos a_i\cos b_i$ 的指数，余弦展开后的两套符号正性均保持。固定面上的场只添 $a$ 的正 Fourier 项。故两荷二点可逐坐标缩短及从轴向拆分到两坐标，得到
$$
        k_{|x-y|_1}\le\langle z_x^2\bar z_y^2\rangle_h
                      \le k_{|x-y|_\infty}.
$$
这些反射面也都有普通反射正性。有限图中先取对所用平面对称的自由域，再送穷竭，所有磁矩在增边增场下有极限。角荷不平衡的词先补齐共同自由点上的荷即可。

取 $y=r e_1$。对 $H_{\star y}(0)$ 在两点中垂面作反射 Cauchy，得其至多 $\sqrt{k_r G(0,y)}$。用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)及 $H_{\star\star}(0)=U$，
$$
              U G(0,y)\le2m H_{\star y}(0)
       \quad\Longrightarrow\quad
              U\le C\epsilon B b_r \qquad(1\le r\le s).             \tag{2}
$$

## 分离二荷的固定阶上界

在直径 $O(r)$ 的层内方块，取 $p$ 枚互距至少 $c_0r$ 的双荷，符号任意，总荷零，$p$ 固定，$r\le s$。则有
$$
        \left\langle\prod_{j=1}^p z_{x_j}^{\pm2}\right\rangle_h
                              \le C_{p,c_0} (B b_r)^p .             \tag{3}
$$
下面说明[多标记的短偶极递推](../../large-charge/onefar.md#固定倍率和多标记比较)的所需输入在层内成立。

第一，若 $i,j$ 到 $x$ 均至少 $c_0 r$，允许 $i,j$ 极远，则
$$
                         H_{ij}(x)\le C_{c_0} B b_r g_r .          \tag{4}
$$
以 $x$ 为原点。按最大坐标将 $i,j$ 各接至同方向的有号坐标轴上距原点 $\lfloor c_0 r/4\rfloor$ 的点。正交的两个轴点间以两者之和中继，相反的两个以正交轴点中继。每段两端都能放在一个坐标面远离原点的一侧，三点到镜面的距离均至少 $c r$。用[逐腿反射](../../large-charge/pointmirror.md#反射和链)，二荷一侧的反射范数至多 $C B b_r$，另一侧由普通 Wick 上界至多 $C g_r$。后者在带场图上是同一结论，因为反射后的四腿中每条跨面腿距离至少 $c r$，各同侧两腿同号，直接把外场接到共同自由点即可用普通 Wick。沿链用同号三角相加，内部中继点的 $G$ 分母至少 $c g_r$，外端的 $G$ 分子至多 $C g_r$。$r$ 有界时取常数。

第二，若 $x,y,w,z$ 在同一 $O(r)$ 盒中且两两距离至少 $c_1r$，记 $C(P)$ 为该场的荷矩，$D=x-y$。则
$$
 \begin{aligned}
  C(2D+w-z)G(x,y)
       &\le C(2D) C(D+w-z)+H_{yz}(x)H_{xw}(y),\\
             C(2D+w-z)&\le C_{c_1}(B b_r)^2 g_r .
 \end{aligned}
$$
首行由两表的[差向交换](../../large-charge/dipole.md)从 $x$ 出发，只可终止于 $y$ 或 $z$。再用 (4) 和普通 Wick 即可。

第三，统一选各双荷的辅助点 $v_i$，沿层内同一轴移动 $l=\lfloor c r\rfloor$，$c>0$ 足够小，仅依赖 $p,c_0$。对任意取向的辅助偶极 $Q=\sum_{i\in I}\pm(x_i-v_i)$，有 $C(Q)\ge G(0,l e_1)^{|I|}/2$。确实跨中心普通二点至多 $C_{c_0}g_r$，但 $G(0,l e_1)\ge g_l$。用 $g_l/g_r\gtrsim r/l$，照[短偶极下界 (5)](../../large-charge/hardycharge.md#交换及其基本估计)逐个加入即可。所有辅助距离和原距离都在固定倍率内，故用 $g_r$ 作普通偶极单位只改常数。

现在普通腿各付 $a_r$，双荷各付 $B b_r$。仅余一枚双荷时，和真空交换，同时取出双荷的两名伙伴，用 (4)，其余以普通 Wick 收尾。两枚异号双荷各带一反号辅助腿时，以这两枚短偶极为交换背景，若从一枚双荷出发到另一枚，就用上面第二项估计，其余输出最多各剩一双荷。一般情形取一枚正双荷及全部负双荷的辅助偶极为背景，在中心取原符号。交换一腿后，首份双荷数下降，另一份至多有两枚双荷且有上述反号辅助腿。每个辅助偶极增加两枚普通腿，其费用由背景分母吸收。细项见所引[短偶极递推](../../large-charge/onefar.md#固定倍率和多标记比较)。递推时若辅助点已经占有标签，仍用同一点；同址的重复普通标签同号。这样得到 (3)。有界 $r$ 用一作上界。

## 一条场路穿过多个标记

有限图取纵场端到纵场端的[实颜色路](../arm/vacuum.md#记号与抽路)未归一测度 $\mu_{hh}$，两端按有序方式取，$T_x=1-p_x^2$ 为该路的[绝对时间](../arm/damping.md#有场的随机削弱)。在某处全部配对共有 $n$ 对，其中该路占 $j$ 对，给定配对后 $T_x$ 的均值为 $j/(n+1)$，在互异点间条件独立。由[同点切口](../arm/pairing.md#一枚访问点)，
$$
                           \int T_x\,d\mu_{hh}=2\langle z_x^2\rangle_h .
$$
对互异 $x,y$ 有
$$
  \langle z_x^2\bar z_y^2\rangle_h\le
   \langle z_x^2\bar z_y^2\rangle_0
       +C\int T_xT_y\,d\mu_{hh}
       +\langle z_x^2\rangle_h\langle z_y^2\rangle_h .              \tag{5}
$$
这三个项分别按 $x,y$ 标签间的实际配路有两条、一条、零条来计。两条时可以逐路撤去纵场。零条时先抽两条 $x$ 到场的路，余下两条的质量按 Ginibre 不超过原图的同点二荷。只剩一条直配时，连接次序恰为场、$x$、$y$、场。接回两处标记成为一条有序场路。每个切口有两种新腿分派，局部配对比为 $1/[2(n+1)]$，两枚直配复腿内积为二，复腿和场的内积为一。这给出中间项，任取 $C\ge8$ 已足够。场端副本在指数展开中保留标号。

反过来，对互异 $x_1,\ldots,x_p$，$p$ 为偶数，有
$$
       \int\prod_{j=1}^p T_{x_j}\,d\mu_{hh}
          \le C_p\sum_{\substack{\sigma_i=\pm1\\\sum\sigma_i=0}}
                  \left\langle\prod_j z_{x_j}^{2\sigma_j}
                                                    \right\rangle_h.  \tag{6}
$$
把场路上的两枚外端复原为纵色场腿，在每个 $x_j$ 选择一次接合，按次序切断，依次放交替符号双荷。所有相邻段的两个复腿异号，首末复腿与纵场相接，因而所有配对因子为正。把同一标记处的两腿接回可恢复整条路和所选接合，至多损失两个取向及只依赖 $p$ 的标号数。局部配对比仍给上述分母。余下未要求连接的项也非负，故放开限制得 (6)。这一步使用**同一条**开路，不是若干场路上标记数的乘积。

## 层内分格与吸收

对边长 $r\le s$ 的格点方块 $F$，令 $D_F=\sum_{x\in F}T_x$，
$$
       P_j(F)=\limsup_{\Lambda\uparrow\mathbb Z^3}
                     \int D_F^j\,d\mu^\Lambda_{hh},\qquad
       \gamma_r=r^2 b_r .
$$
每次在位置固定后才取自由盒上极限。无需全场路测度的总质量在穷竭时有界。由 (2)，$P_1(F)\le C\epsilon B\gamma_r$。取固定 $D_2<\rho<2$，再取充分大的固定偶数 $p$ 使 $p(2-\rho)>2$。断言
$$
                    P_p(F)\le C_p(B\gamma_r)^p .                    \tag{7}
$$
确实对互距至少 $r/L$ 的 $p$ 个标记乘积使用 (6)、(3)，固定大整数 $L$。在 $D_F>0$ 时依 $T_x/D_F$ 独立抽 $p$ 点。若合格概率小于一半，则在边长 $r/L$ 的分格中，某子格承载至少 $c_p D_F$，因为每格只有有界多个邻格。否则 $D_F^p$ 至多是合格的有序乘积和的两倍。若 $r=L^n$，对全体方块取上确界 $P_p(r)$ 得
$$
      P_p(r)\le C_p L^2 P_p(r/L)+C_{p,L}(B\gamma_r)^p .
$$
因 $\gamma_{r/L}/\gamma_r\le C L^{-(2-\rho)}$，可选 $L$ 使递推吸收。底层 $T_x^p\le T_x$，一般边长用有界多个较小的 $L$ 幂次方块覆盖。这就证明 (7)。

在有限体积内先插值再送极限，有
$$
       P_2(F)\le P_1(F)^{(p-2)/(p-1)}P_p(F)^{1/(p-1)}
          \le C\epsilon^{(p-2)/(p-1)}(B\gamma_r)^2 .
$$
取 $F$ 的边长为 $\lfloor r/4\rfloor$，在其中两枚互相分离距离可比于 $r$ 的固定比例子方块上平均 (5)。左边至少为 $k_r$，第一项至多 $C b_r^2$，第二项至多 $C P_2(F)/r^4$，第三项由 (2) 控制。因此
$$
           k_r\le C b_r^2+C\epsilon^{(p-2)/(p-1)}B^2 b_r^2
                     \qquad(1\le r\le s).
$$
有界小半径直接增大第一项常数。除以 $b_r^2$ 后取最大，选 $\epsilon_0$ 足够小即得 (1)。过程只使用了所选平面上的磁化小量和两维的分格条件 $D_2<2$，没有把三维的平方可积性用在临界二荷上。
