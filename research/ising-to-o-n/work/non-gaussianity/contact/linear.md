# 纯接触的判据只需一个原格点和线性过去

**研究稿，待复核。** 三维最近邻零场铁磁 XY，取磁化率阈值 $\beta_\chi$ 的全格自由极限。不假设磁场高斯。写 $x=(n,y)\in\mathbb Z\times\mathbb Z^2$，$z_x=e^{{\rm i}\theta_x}$，
$$
   G(x)=\langle z_x\bar z_0\rangle,\qquad g_R=G(Re_0),\qquad
   X_R=\sum_{|x|_\infty\le R}G(x),\quad a_R=X_R/R^3,\quad r_R=g_R/a_R .
$$
以 $P$ 表示给定全部 $n\le0$ 自旋的条件期望，$L_l$ 表示到 $-l\le n\le0$ 的全部自旋及其共轭张成的闭线性空间的正交投影，$0\le l\le\infty$。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)及反射，$Pz_{Re_0}$ 只读 $n=0$ 一层，$\|Pz_{Re_0}\|_2^2=g_{2R}$。

## 判据

以下三项等价。

* 按 $X_R$ 定标的协方差没有纯接触子列。
* 在所有充分大二进 $R$，$\|L_R z_{Re_0}\|_2^2\gtrsim g_{2R}$。
* 在所有充分大二进 $R$，$\|L_\infty z_{Re_0}\|_2^2\gtrsim g_{2R}$。

更具体，若存在纯接触列，可另取一列二进 $R$ 使 $r_R\to0$ 且所有固定 $v>0$ 有 $g_{\lfloor vR\rfloor}\asymp_v g_R$。在这样的列上
$$
 \boxed{\begin{aligned}
  \frac{\|L_\infty z_{Re_0}\|_2^2}{g_{2R}}
        &\lesssim \sqrt{r_R},\\
  \frac{\|L_l z_{Re_0}\|_2^2}{g_{2R}}
        &\lesssim d\, r_R(1+\log_+(1/(d^2r_R))),\qquad
                      1\le d=1+l/R\le r_R^{-1/2}.
 \end{aligned}}                                                       \tag{1}
$$
特别地，全部过去的最佳线性预测只取到实际镜面预测的消失比例。这里比较的是**相对**平方范数，即使两者本身都趋零。[固定正窗的绝对差](../../large-charge/predictgap.md)与[宽窗的有限时间比较](../spectrum/slab.md)的目标不同，后两项可以保留尺度归一后非零的磁窗信号。

## 有内侧比较时

无纯接触子列给 $X_s/X_R\lesssim(s/R)^\delta$ 于 $s\le R$ 和某个 $\delta>0$，见[二点与接触质量](../../os/field.md)。于是 $g_{4R}\asymp g_R\asymp a_R$，用[舍去内盒](../ratio/record.md#先用普通臂归一)。取 $-R\le n\le0,\ |y|_\infty\le R$ 内自旋的和作预测变量。与目标的配对至少为 $cR^3g_{4R}$，平方范数至多 $C R^3 X_R$，故第二项成立。第二项显然蕴含第三项。

## 选出轴值可比的纯接触列

若有纯接触子列，则能找到任意长的连续二进指标段上 $r_{2^i}$ 同时任意小。确实按[纯接触的位移测度](../../os/field.md)，在任意固定倍率壳的相对质量趋零；轴值乘半径三次方被一个固定倍壳质量支配。取邻近二进倍率即可。

取 $\epsilon\downarrow0$。从上述长段首点 $s$ 起取第一个 $t>s$ 使 $r_{2^t}\ge\epsilon$，取法使 $r_{2^s}<\epsilon$ 且 $d=t-s\to\infty$。这样的 $t$ 存在，因为若此后一直接触比很小，由 $X_{2u}-X_u\lesssim u^3 g_u$ 得 $X$ 的上指数小于一，与 $X_u\gtrsim u$ 矛盾。写 $U_i=\log_2(g_{2^i}/g_{2^{i+1}})$，则
$$
                 U_i\ge0,\qquad \sum_{i=s}^{t-1} U_i\le 3d .
$$
由两端 $r$ 的次序和 $X$ 不减即得。在 $[s+d/3,t-d/3]$ 可取 $j$ 满足对每个 $1\le h\le j-s$ 都有 $\sum_{i=j-h}^{j-1}U_i\le C h$，见[单侧最大函数](../ratio/cliff.md#用一个二进比检测另一种异常)。于是 $R=2^j$ 有固定向内倍率比较，向外由轴向对数凸性。$r_R\to0$，故任意固定倍率处的 $r$ 同样趋零，的确是纯接触列。

## 一个时间延拓

现在只要求 $g_{\lfloor vR\rfloor}\asymp_v g_R$，隐常数允许依赖这些固定倍率的比较常数。横向频率记为 $p$，时间频率记为 $\omega$，积分用概率 Haar。由[轴向谱比较 (3)](../../large-charge/exponent.md#轴向谱的单步降幅)及[滑动红外](../../infrared/scale.md)，
$$
            \widehat G(\omega,p)\gtrsim
                  \frac{X_R}{1+R^2(\omega^2+|p|^2)}                 \tag{2}
$$
几乎处处成立。对小频率用 $\widehat G(q)\ge F(|q|_1)-C$，$F(t)\gtrsim t^{-1}$ 可吸收常数；远离零时右边一致有界，而 $\widehat G$ 有严格正的一致下界。后者只需在任意有限线性组合中先给定偶子格，奇点条件独立且单点条件方差有正下界，再交换奇偶取平均。

对 $n\ge0$ 写
$$
       C_n(p)=\int e^{{\rm i} n\omega}\widehat G(\omega,p)
                              \frac{d\omega}{2\pi}
             =\int e^{-n E}\,d\nu_p(E).
$$
这是[横频的正转移](../spectrum/slab.md#逐横频的转移谱)，且 $E\ge c |p|$ 由[联合谱锥](../../ward/flux/cone.md)。有
$$
                   C_{R/2}(p)\lesssim R g_R /|p| .                  \tag{3}
$$
具体地，对 $G(R/2,y)$ 在 $|y|\le R$ 的光滑截断直接用 $C R^2 g_R$，二阶分部求和另给 $C g_R/|p|^2$。在 $|y|\asymp u$ 的二进壳 $u\ge R$，轴值由[逐点比较 (6)](../../continuity/prediction.md#逐点的尺度比较)至多为 $CRg_R/u$，切向一、二阶差分另得 $u^{-1},u^{-2}$，用同文的正空带及联合谱锥。每壳的 Fourier 变换至多 $C Rg_R u\min(1,(u|p|)^{-2})$，求和即得 (3)。该和离零一致收敛并且在二维频率中被可积函数支配，故确实给出前述密度。

令 $w_j=C_{R+|j|}(p)$，把与每个已知过去时刻的配对偶延拓至整条时间轴。有限 $l$ 时再乘取值于 $[0,1]$ 的截断，在 $|j|\le l$ 恒一，$|j|\ge l+R$ 时为零，一步差至多 $C/R$，仍记作 $w$。正谱及锥给
$$
  |w_j|+R|w_{j+1}-w_j|\lesssim C_{R/2}(p)e^{-c(R+|j|)|p|}.
$$
确实一步差多一个 $1-e^{-E}$，用 $O(R)$ 的正深度吸收即可。记时间 Fourier 变换为 $\widehat w$。用 (2)、Parseval 和几何级数，
$$
 \int\frac{|\widehat w(\omega)|^2}{\widehat G(\omega,p)}
                   \frac{d\omega}{2\pi}
      \lesssim \frac{C_{R/2}(p)^2}{X_R}
               e^{-c'R|p|}\min(R+l,1/|p|).                          \tag{4}
$$
$R^2|p|^2$ 由缩小指数常数吸收。

## 两个逐频代价取小

对固定横频和任意有限时间系数，预测配对平方除以预测变量的平方范数至多是 (4)，由加权 Cauchy 得到。另有上界 $C_{2R}(p)$，因为同一反射面上任意过去组合与 $z_{Re_0}$ 的配对，可在后者一侧用镜像范数。等价地逐个 $v=e^{-E}$ 使用矩阵 $(v^{|i-j|})_{i,j\ge0}$，配对列是 $v^R$ 乘第零列，最后对谱积分用 Cauchy。故总预测平方范数至多是这两个界取小后对 $p$ 的积分。此处只对有限格点组合先作估计，再取闭包，不需要逐频选出最优预测。

由 (3) 及 $C_{2R}(p)\lesssim e^{-cR|p|} C_{R/2}(p)$，将 $s=R|p|$ 代入二维积分，得到
$$
          \frac{\|L_l z_{Re_0}\|_2^2}{g_R}
                 \lesssim\int_0^\infty e^{-cs}
                    \min\{1,(r_R/s)\min(d,1/s)\}\,ds .              \tag{5}
$$
令 $d=\infty$ 时在 $\sqrt{r_R}$ 拆开。$d\le1/\sqrt{r_R}$ 时在 $r_R d,\,1/d$ 拆开。即证 (1)，也完成第三项到第一项。
