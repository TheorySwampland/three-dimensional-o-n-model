# 用三枚时间标记在两根强空轴上保留三份二荷

研究推导，待复核。取[两端包络](double.md)的三、四分量有限偶周期，允许易面差 $q\ge0$ 和被动实场 $h\ge0$。以下在三次标记的有序路径上工作，两个原端点均放到整张表 $\Sigma$。每个标记给出一处同号双荷，因而只须两根同强的空轴。本页不使用形式上的第三轴。

## 量和尺度

置 $z=X+\mathrm iY$，$C$ 表带正负标签的矩，$-2\Sigma$ 表两枚各按全图求和的负腿。以下用复标号的归一，
$$
 \begin{gathered}
   K_{xy}=C(x-y),\quad S=\sum_y K_{xy},\qquad
   H_{uv}(x)=C(2x-u-v),\\
   w_{xy}=H_{y\Sigma}(x),\quad H=H_{\Sigma\Sigma}(x).
 \end{gathered}
$$
取[两端包络 (1)](double.md)中包络最小的一档 $R$，写
$\theta=m(R)/X_R=\Theta(u)$，$X_*=X_R$。若最小值一来自另添的一，以下可取常数档并允许 $\theta\asymp1$。允许将邻域指数 $\eta$ 一次缩小，使大 $R$ 时
$$
       S\ge c R^{1200},\qquad
          \sup_{|x|\ge R^{80}} K_{0x}\le C R^{-70}.
$$
第一式沿用该页 (3) 的证法，只扩大固定幂次的局部输运范围。还用 $\theta\ge cR^{-3}$。小 $R$ 时取 $\theta\asymp1$，远距处只需 $K\le1$。

取固定 $A\ge2$，令 $r,n$ 为二进尺度，
$$
       R^{100}\le n/A,\qquad n\le r .
$$
定义 $d_r=K_{0,\lfloor r/(16A)\rfloor e_1}$ 及
$$
       U_r=r^3 d_r+1/r^{1/2}.
$$
只在 $r\le L$ 使用，$L$ 为周期边长。若 $R$ 有界，可以另令 $n$ 大于仅依赖 $A$ 及小档门槛的常数。下面估计无需真实 $\theta$ 有任何幂次上界。

固定 $y$，有
$$
 \boxed{\quad
 \sum_{\substack{|x-z|\le2n\\ r/(2A)\le |x-y|,\,|z-y|\le4r}}
      ^{\prime}
 C(2x-2y+2z-2\Sigma)
       \ \le\ C_A S^2 \theta^3 (n/r)^{3/2} U_r^2 .
       \quad}                                                       \tag{1}
$$
撇号要求 $|x-z|\ge n$。下方范围同时限制 $|x-y|$ 和 $|z-y|$。在实际使用中 $y$ 是时间次序上的中间标记。近于 $x$ 或 $z$ 而远于另一端时，不在这里付费。[时间间隔分割](interval.md)处理这种情形。

## 已有的局部量

写 $Q_x=x+Q_R$，设
$$
 \begin{aligned}
   F_{xy}&=\sum_{i\in Q_x} H_{yi}(x),\\
   J_{xy}&=\sum_{i\in Q_x,\ j\in Q_y} C(2x-2y-i+j),\\
   a_{xy}&=F_{xy}/X_*,\qquad b_{xy}=w_{xy}/S,\qquad j_{xy}=J_{xy}/X_*^2 .
 \end{aligned}
$$
各量对 $x,y$ 交换对称，由平移、空间反演及复共轭即得。$H\lesssim S^2\theta$ 由[真实图的弱腿估计](../stream/packet.md)或[两端包络 (1)](double.md)及 Cauchy。还有
$$
 \begin{aligned}
   \sum_{i\in Q_x} H_{i\Sigma}(x)&\lesssim m(R)S ,\\
   \sum_{v} (a_{vy}+b_{vy})&\lesssim_A\theta U_r,\qquad
   \sum_{v} j_{vy}\lesssim_A\theta^2 U_r,\\
   \sum_v (a_{vy}^2+b_{vy}^2)&\lesssim_A \theta^2 U_r^2/r^3 .
 \end{aligned}                                                       \tag{2}
$$
后三个和限 $r/(2A)\le|v-y|\le4r$。第一式是[两端包络 (4)](double.md)。余式把[逐壳估计 (2)–(3)](shell.md)在这里所遇有界数目的二进壳相加，再用壳上 $K\le d_r$。误差项可用 $R^{30}/r\le C\theta^2/\sqrt r$。小 $R$ 时直接抽普通腿，$J_{xy}$ 至少有一对跨窗，故 (2) 同样成立。

## 同时摆三对辅助腿

对 $i\in Q_x,\ l\in Q_z,\ j\in Q_y$ 取
$$
                       Q=x-i+z-l+j-y .
$$
设 $\delta=C R^{-70}$，小档取一。不同中心附近的两个普通端相连至多付 $\delta$，其中一个中心为 $y$ 时至多付 $d_r$。有
$$
                     \sum_{i,l,j} C(Q)\gtrsim X_*^3 .
$$
确实用[多个偶极的分母](../../../ising-to-o-n/work/large-charge/tensorhardy.md#多个辅助偶极的分母)，限于每对自己的 $K\ge cX_*/R^3$ 的点。每窗在此限制下的 $K$ 之和仍至少为 $c' X_*$，较小项的总和可先用点数排除。不同中心的上界 $\delta$ 足够小。若 $R$ 有界，可只留 $i=x,l=z,j=y$，同点模平方之积由有界单点条件密度得到正底。

在 $P=2x-2y+2z-2\Sigma$ 与 $Q$ 两表上用[带背景交换 (4) 与同号双腿抽取 (5)](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)。先冻结各表的一枚 $x,z,-y$，指定第一表的另一枚 $-y$ 交换。只有下列两类及其 $x,z$ 互换形式。此处和下文两枚 $\Sigma$ 可先固定再分别求和。

* 连同 $+x$ 移至第二表。第一表抽出 $2z$ 得
  $$
         C(x-y+2z-2\Sigma)\lesssim d_r H+S w_{zy}.
  $$
  第二表为 $C(2x-2y-i+j+z-l)$。与真空交换抽普通腿 $+z$。接 $-l$ 的一项求和为 $O(X_* J_{xy})$。若接 $-i$，这对至多 $\delta$，其余普通配对至少有一对从 $x$ 到 $y$。若接 $-y$，这对至多 $d_r$，余下两枚 $+x$ 至多有一枚可在本窗配走。于是第二表总和至多
  $$
                     C(X_* J_{xy}+R^9\delta d_r).
  $$

* 把 $-i$ 从第二表移来。第一表抽出 $2x$ 得
  $$
   \begin{aligned}
     C(2x+2z-y-i-2\Sigma)
       &\lesssim H_{yi}(x) H + H_{i\Sigma}(x) w_{zy}\\
       &\quad +w_{xy} H_{i\Sigma}(z)+H H_{iy}(z).
   \end{aligned}
  $$
  对 $i$ 求和，由 (2) 首式及普通配对得上界
  $$
           C(F_{xy} H+m(R) S w_{zy}
                         +R^3 S\delta w_{xy}+R^3 H\delta d_r).
  $$
  第二表 $C(x+z-2y+j-l)$ 再抽 $+z$，接 $-l$ 或接 $-y$。对 $l,j$ 求和至多
  $$
                      C(X_*F_{yx}+R^6\delta d_r) .
  $$
  这里两份输出求和的指标互不重叠，故可直接相乘。

把上界相乘相加并除去分母及 $S^2$，用 $H/S^2\lesssim\theta$、$X_*\gtrsim1$、$R^9\delta\lesssim\theta^2$。得到
$$
 \begin{aligned}
 \frac{C(P)}{S^2}
 &\lesssim
       (j_{xy}+\theta^2 d_r)(\theta d_r+b_{zy})\\
 &\quad +(a_{xy}+\theta d_r)
       (\theta a_{xy}+\theta b_{zy}+\theta b_{xy}+\theta^2 d_r)
                      +\text{交换 $x,z$ 的两项}.
 \end{aligned}                                                       \tag{3}
$$
每个右端项保留三份 $\theta$ 的来源。只在第一表单独抽一枚双荷会出现 $w_{xy} w_{zy}$，少一份。

## 两次求和

在 (3) 第二行用二次平均放大，同一位置的平方和用 (2)，另一位置选择数至多 $C n^3$。合计至多 $C_A\theta^3(n/r)^3 U_r^2$。第一行先固定 $x$，对 $z$ 求和并用 Cauchy，
$$
       \sum_{|x-z|\le 2n}^{\prime}(\theta d_r+b_{zy})
                        \le C_A (n/r)^{3/2}\theta U_r ,
$$
其中仍要求上述距 $y$ 的壳限制。再对 $x$ 用 (2) 的一次和即得 (1)。

这控制实际三枚切口组成的指定路径。分子还包括一对双荷自成两条连接、另一双荷连到两个外端的部分，故不能对 $z$ 任意求和并保持同阶。
