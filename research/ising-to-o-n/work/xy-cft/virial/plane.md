# 单格层上的多尺度三次磁读数与真实一步的对数增益

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。以下对每个大整数 $R$ 成立，不要求母尺度有幂律或已经取到连续极限。固定一张坐标面 $\Pi$，在各平行层上记第一实分量为 $\sigma_x$，写
$$
 g(x)=\mathbb E\sigma_0\sigma_x,\qquad
 a_r^2=X_r/r^3,\qquad X_r=\sum_{Q_r}g,\qquad
                B_R=\sum_{Q_R\cap\Pi}g .
$$
此处 $a_r$ 取平方根，与[奇磁词投影](../stress/odd.md)相同。$B_R$ 是平面二点和，不是二荷上包络。$P$ 为[相邻层](noise.md#正谱的加强)在真实单层边缘上的条件期望。

## 结论

存在确定的平移协变奇多项式 $Y_{R,x}$，只用同层 $x+Q_{R^{1/16}}$ 中的第一实分量，总次数至多三且每个坐标次数至多一。对任意支在平面 $Q_R$ 内的实权 $v=(v_x)$，令
$$
             F=\sum_x v_x\sigma_x,\qquad Y=\sum_x v_xY_{R,x}.
$$
有固定 $C,c>0$ 使
$$
 \boxed{\begin{aligned}
   \mathbb E|Y-F|^2 &\le C B_R(\log R)^{-c}\,\|v\|_2^2,\\
   \mathbb E|Y(1)-Y(0)|^2
      &\le\langle Y,(P^{-1}-P)Y\rangle
                  \le C(\log R)^{-1}\,\|v\|_2^2,\\
   \mathbb E|F(1)-F(0)|^2 &\asymp\|v\|_2^2 .
 \end{aligned}}                                                     \tag{1}
$$
$(0),(1)$ 指同一份原格点中真实相邻的两层。中间上界还适用于给每点独立加入方差 $\beta_\chi^{-1}$ 的高斯扰动后 $Y$ 的均方变化。对任意整数 $m\ge1$，$\mathbb E|Y(m)-Y(0)|^2\le C m(\log R)^{-1}\|v\|_2^2$。

尤其在[有完整过去的非高斯纪录](record.md)上，$B_R\asymp R^2 a_R^2$，取 $v_x=a_R^{-1}R^{-2}f(x/R)$，$f$ 为固定光滑面窗。这时 $Y$ 恢复 $F$ 到均方误差 $O_f((\log R)^{-c})$，并把原格一步均方变化从 $R/X_R$ 压到 $O_f(R/(X_R\log R))$。两种读数可取同一份场极限。此结论没有将原线性磁读数本身的一步费用压低。

## 每一尺度的局部读数

由[增长纪录 (1)](record.md#超一次增长纪录上的非高斯正下密度)，可在
$R^\delta\le r\le R^{1/16}$ 中选至少 $c_0\log R$ 个二进尺度满足该文条件，$\delta>0$ 固定充分小。取到 $R^{1/16}$ 的全部合格尺度，再去掉 $R^\delta$ 以下的即可。对每个这样的 $r$，以固定非负平滑紧支平面概率窗在 $Q_{1/2}$ 采样，归一成位置 $i\in\Pi$ 上的权 $f_{r,i}\lesssim r^{-2}$，总质量一。记 $Z_r=a_r^{-1}\sum_i f_{r,i}\sigma_i$。由[原格平面收敛及亏损](record.md#同一格距的单层磁迹)，负四阶累积量有统一正下界，且
$$
       \sup_j\sum_i f_{r,i}g(i-j)\le C a_r^2,\qquad
       \sup_j\sum_{|i-j|<e r} f_{r,i}g(i-j)\le C a_r^2 e^\eta
                            \quad(1/r\le e\le1).                      \tag{2}
$$
第一式对平面外的 $j$ 亦成立，用位置单调性即可。第二式由同文 (6) 分壳。

写 $f_i=f_{r,i}$，用同层三枚互异位置的有号组合
$$
    W_{ijk}=g(i-j)\sigma_k+g(j-k)\sigma_i+g(k-i)\sigma_j
                                                 -\sigma_i\sigma_j\sigma_k .
$$
在以下带撇号求和中三枚点的两两最大范数距离均至少 $e r$，$e>0$ 是固定充分小的常数。定义
$$
        U_r=a_r^{-2}\sum_{i,j,k}' f_i f_j f_k W_{ijk},\qquad
       c_r=\lim_{|y|\to\infty}\frac{\mathbb E[U_r\sigma_y]}{g(y)}.
$$
则有 $0<c_*\le c_r\le C_*$。极限存在按[单个远点](../stress/odd.md#结论)逐项使用。先不加撇号，此时 $U_r=a_r(3\mathbb E Z_r^2\,Z_r-Z_r^3)$。按[三腿亏损下界 (1)](../pole/deficit.md#有限图定理)，用 (2) 再作一次固定场单位调整后即得 $c_r\gtrsim1$。这里先固定 $r$，再令 $|y|\to\infty$，$g(y-i)/g(y)\to1$。逐色 Wick 给每组三腿的亏损非负，除以 $g(y)$ 后的上极限至多为这三处 $g$ 的和。去掉 $|i-j|<e r$ 的项，第一处 $g(i-j)$ 按 (2) 付 $C e^\eta$，其它两处先积第三条腿，付 $C e^2$。故可固定 $e$ 使正下界保留。无截断的同一 Wick 估计也给上界。

取 $Y_{R,x}$ 为这些 $U_r/c_r$ 移到 $x$ 后的算术平均，平移取本层的两个方向。如此 $Y$ 在每个磁分量坐标上至多一次。保留间距也使每个三腿词能直接用分离点投影。

## 真层的磁窗误差

由 (2) 以及六阶 Wick，$\|U_r\|_2\le C a_r$。记 $E_{r,x}$ 为 $U_r/c_r$ 移到 $x$ 再减 $\sigma_x$。若 $d=|x-y|_\infty\ge R^{1/8}$，对全部所选 $r,s$ 有
$$
             |\mathbb E[E_{r,x} E_{s,y}]|
                          \le C g(x-y)(\log R)^{-c}.                 \tag{3}
$$
事实上 $E_{r,x}/a_r$ 为以 $a_r$ 作每条腿单位的一、三次分离点词的线性组合，系数绝对和有统一上界，且其无穷远单腿系数为零。该组合中每个一腿的点位可在整个内块移动。另一端同理。直接用[两个可动端 (2)](../stress/mass.md#结论)，因为 $r,s\le d^{1/2}$，该式在此范围已有固定负对数幂余项。乘回两端单位即得 (3)。这一步没有将面窗改成有体密度的窗。

全尺度有 $B_R\gtrsim X_R/R\gtrsim R^{1/3}$，先压缩法向坐标，再用[反射下界](../../os/reflection.md#所有尺度的幂次)。而 $B_{2R}\lesssim B_R$ 由位置单调性。故对 $d<R^{1/8}$ 使用统一常数的平凡相关界，行和 $O(R^{1/4})$ 仍小于 $C B_R(\log R)^{-c}$。对 (3) 求行和后在尺度上平均，Schur 界得到 (1) 首式。

## 每一点的一阶项与高阶项

用 $U_{r,x}$ 表示移到 $x$ 的局部读数，$\partial_i$ 表在实磁分量上的偏导。对 $r\le s$，
$$
  |\mathbb E[(\partial_i U_{r,x})(\partial_i U_{s,y})]|
                  \le C f_{r,i-x} f_{s,i-y}(a_s/a_r)^2
                  \le C f_{r,i-x} f_{s,i-y}\,r/s .                    \tag{4}
$$
事实上 $\partial_i U_{r,x}$ 中的余下两枚腿始终为 $g(j-k)-\sigma_j\sigma_k$ 的形式，系数是 $3a_r^{-2} f_{r,i-x} f_{r,j-x}f_{r,k-x}$ 乘间距指示函数。对两组用[跨组协方差界](../../os/cluster.md)，两根跨边先在 $s$ 端求和，由 (2) 付 $C a_s^4$，其余端权和不超过一。末式用[滑动红外](../../infrared/scale.md)。把 $|v_x v_y|$ 乘回，对 $i,x,y$ 求和，两个概率卷积在 $\ell^2$ 上范数至多一。二进尺度间的 $r/s$ 可几何求和，因此
$$
                 \sum_i\mathbb E|\partial_i Y|^2
                                   \lesssim \|v\|_2^2/\log R .       \tag{5}
$$

对 $p=2,3$，有
$$
   \|\partial_{i_1}\cdots\partial_{i_p} U_{r,x}\|_2
                   \le C a_r^{1-p}\prod_{\nu=1}^p f_{r,i_\nu-x}.
$$
$p=2$ 的剩下一枚腿以 (2) 给二次范数 $O(a_r)$，$p=3$ 则为常数项。两份右端相乘，对所有 $i_\nu$ 求和，卷积 $\sum_i f_{r,i-x} f_{r,i-y}$ 是 $y$ 的概率核且上界为 $C r^{-2}$。故
$$
   \sum_{i_1,\ldots,i_p}\mathbb E
     \left|\partial_{i_1}\cdots\partial_{i_p}\sum_x v_x U_{r,x}\right|^2
       \le C \left(\frac{r}{X_r}\right)^{p-1}\|v\|_2^2 .             \tag{6}
$$
$r/X_r\lesssim r^{-1/3}\le C R^{-\delta/3}$。由 Jensen 对尺度平均后同样可用。

给各坐标加入方差 $\beta_\chi^{-1}$ 的独立高斯 $\zeta$，则 $\mathbb E_\zeta Y(\sigma+\zeta)=Y(\sigma)$。在每个变量上次数至多一，故不同非空子集的扰动项关于噪声正交。于是 (5)、(6) 及[逆谱比较 (4)](noise.md#正谱的加强)给
$$
 \begin{aligned}
       \langle Y,(P^{-1}-P)Y\rangle
      &\le \mathbb E|Y(\sigma+\zeta)-Y(\sigma)|^2\\
      &=\sum_{p=1}^3\frac{\beta_\chi^{-p}}{p!}
          \sum_{i_1,\ldots,i_p}
           \mathbb E|\partial_{i_1}\cdots\partial_{i_p}Y|^2
                           \lesssim \|v\|_2^2/\log R .
 \end{aligned}
$$
这证明第二行。$m$ 层版本用[整步比较](noise.md#正谱的加强)。最后，(1) 第三行的上界由[线性差分](vertical.md#短步线性项)得到。下界把一层上的支撑按格点奇偶分成两类，取平方权和较大的那一类。给定其它全部自旋，所留各点独立，单点条件密度相对于均匀测度有严格的统一正下界。因此这些自旋对 $F(1)-F(0)$ 的条件方差贡献至少为 $c\|v\|_2^2$。

## 对连续磁场的解释

在 (6) 的二点幂界成立的母尺度上，此处指[非高斯纪录的式 (6)](record.md#同一格距的单层磁迹)，按面内距离求和连同 $B_R\gtrsim X_R/R$ 得 $B_R\asymp X_R/R$。于是 (1) 给出开头的定标结论。对平面及有限个其它体磁窗的混合矩，$Y$ 也可直接替换 $F$。确实每个固定偶阶的 $Y$ 一致有界于相应矩范数，分尺度用 Jensen 即可。说明单个尺度的界。每个 $U_r/a_r$ 是分离的一或三腿词，单团内任意配对费用有界。在乘积的 Wick 上界中，每团有奇数条腿，至少一条跨边。团心相距 $D$ 时每根跨边可付
$$
                 C K_r(D),\qquad K_r(D)=
             \begin{cases}
                 1 & (D\le 4r),\\
                 g_{\lfloor D/2\rfloor}/a_r^2 &(D>4r),
             \end{cases}
$$
这里 $g_n$ 简记 $g(ne_1)$。近团用 (2) 积分并放开各团的间距限制，远团用位置比较。此核一致有界。对定标的有限支撑窗权，团心分布取 $Q_R\cap\Pi$ 的均匀概率即可。$K_r^{1/2}$ 的行积分和 Hilbert–Schmidt 范数至多为 $C a_R/a_r$，因为 $B_R\lesssim R^2a_R^2$ 且 $r^2a_r^2\lesssim R^2a_R^2$。将每根跨边的平方根分给两端，每团只留一枚跨端，先消去入度零顶点，再用 Hilbert–Schmidt 界处理有向圈，如[三角磁恢复 (3)](fusion.md#读数及其高阶矩)。每团支付 $C a_R/a_r$，恰好抵消该团的归一化。故由 (1) 的二次收敛和插值可得全部固定阶混合矩的替换。此处只处理普通磁窗，不把几何变分自动传给 $Y$。
