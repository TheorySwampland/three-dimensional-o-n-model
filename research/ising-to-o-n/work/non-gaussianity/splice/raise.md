# 真实首穿的角计数与可见微分

**研究推导，待复核。** 采用[两色计数的高斯割](../onset/charge.md)，对未见平面用两列非负计数，不将它们合成一列净数。于是[极坐标旋转](../schur/polar.md)中的首穿位置有正分解。在可见微分项内，每份计数表上可以按实际首穿处任选至多 $R^{1-\epsilon}$ 个位置。所有这些位置合计的绝对费用趋零。对于剩余的离散项，用[辅助场](../schur/common.md)使各次移荷都只付场强倒数。此处没有把各次离散项求和以后的费用压到零。

## 产生与消去

有限连通的两个镜像半图。按[首穿分割](../onset/landing.md#精确首达式)，取 $X=s^3,\ z=s^1+\mathrm i s^2$，$V$ 为后 $N-2$ 个坐标，$N\ge3$。每条割边 $j$ 在本侧的端点记为 $x_j$。记 $c_j=\sqrt{J_j}$ 为割边强度的平方根。取 $0\le u\le1$，$a=e^{-u}c,\ b=e^u c$，下标 $l=a,b,c$ 表示半图核的参数。对标准高斯 $y_j\in\mathbb R^{N-2}$ 和两列非负整数 $n_{j+},n_{j-}$，半图上的割因子为
$$
  \exp\left(l_j y_j\cdot V_{x_j}-l_j^2 |V_{x_j}|^2/2\right)
   \frac{(c_j z_{x_j}/\sqrt2)^{n_{j+}}
          (c_j\bar z_{x_j}/\sqrt2)^{n_{j-}}}
        {\sqrt{n_{j+}!\, n_{j-}!}} .
$$
半图积分除全图零场配分平方根，插入 $A$ 后记为 $B_l(A)$，$B_l=B_l(1)$。用实系数作内积，底 $d\lambda$ 为高斯律乘两列计数测度。右边反射后按复共轭粘合。令 $\partial_j$ 为 $y_j$ 的 $X$ 分量微分，$\delta_j=y_j^X-\partial_j$。对每一计数坐标 $j\pm$ 写产生算子及其伴随为
$$
   (C_{j\pm}U)(n)=\sqrt{n_{j\pm}}\,U(n-\mathbf1_{j\pm}),\qquad
   (C_{j\pm}^*U)(n)=\sqrt{n_{j\pm}+1}\,U(n+\mathbf1_{j\pm}).
$$
负指数取零。共同旋转 $X\mapsto z,\ \bar z\mapsto-2X,\ z\mapsto0$ 对应算子
$$
 D_l=\sqrt2\sum_j
      \left[\frac{c_j}{l_j} C_{j-}\partial_j
                      -\frac{l_j}{c_j}\delta_j C_{j+}^*\right].
$$
确实对半图所有自旋作上述旋转。割因子上可见部分的导数是 $l_j(y_j^X-l_jX_{x_j})z_{x_j}$ 乘原项，负角腿的导数给 $-\sqrt2 c_j\sqrt{n_{j-}}X_{x_j}$ 乘少一枚负腿的项。将两项移到等式另一侧就得
$$
    D_l B_l=0,\quad D_l B_l(X_g)=B_l(z_g),\quad
                  D_b^*=-\bar D_a ,
$$
横线表示交换 $+,-$。

给左起窗 $f\ge0$。按真实首穿停在入步，测试 $|\chi|\le1$ 可以看见整份首段及穿边 $p$。记 $F_{l,p}^\chi$ 为相应的[裸首段半图分子](../onset/create.md#产生一根割边腿)，含半图归一，不乘割边强度。半图内部从 $f$ 到 $x_p$ 的普通桥按 $2\langle X_f X_{x_p}\rangle$ 单位，在割因子内所有自旋，包括计数单项式和可见平方，都用扣段后的实际半径。令
$$
    Y_{l,p}^\chi=\frac{c_p}{\sqrt2} C_{p-} F_{l,p}^\chi,\qquad
    Y_l^\chi=\sum_p Y_{l,p}^\chi,\qquad
    P_l^\chi=\tfrac12\sum_p l_p \delta_p F_{l,p}^\chi .
$$
略去 $\chi$ 表示恒一测试。有
$$
 \boxed{\begin{gathered}
   |Y_{l,p}^\chi|\le Y_{l,p},\qquad
   Y_l=B_l(z_f),\qquad P_l=B_l(X_f),\qquad
   D_b^*Y_a^\chi=2P_a^\chi,\\
   M_\chi(f,g)=\langle Y_a^\chi,B_b(z_g)\rangle
              =2\langle P_a^\chi,B_b(X_g)\rangle .
 \end{gathered}}                                                     \tag{1}
$$
这里 $M_\chi$ 为原图 $f\to\theta g$ 的整桥积分。给定全部可见坐标后角系数非负，故逐处首穿分子有第一项。抽一条 $z_f$ 腿，在首次接到割上的一枚负腿时，选择该腿给 $n_{p-}$，分母给 $1/\sqrt{n_{p-}}$，余下为 $F_{l,p}$。实色则在高斯坐标上用 Hermite 多项式产生一腿。按编号粘合后整桥确定首段，故有两份 $M_\chi$ 公式。扣段后整图的旋转仍作用在同一组割因子，故 $\bar D_a F_{a,p}^\chi=0$。算 $\bar D_a$ 与 $C_{p-}$ 的交换子即得 (1) 中的伴随式。有限图上可先限于有限步，实色的积分分部可以用有界平移的高斯核。计数求和有阶乘分母，各固定次数的移位和导数都可作同样截断再取限。

## 把辅助预测放进旋转

取非负窗 $0\le g\le h$，$h$ 非零。对 $t>0$ 写
$$
      H_l=B_l(e^{t(z_h+\bar z_h)}),\qquad
             m_l=\frac{B_l(X_g e^{t(z_h+\bar z_h)})}{H_l}.
$$
下标同时保留 $y,n$。每个计数表的 $H_l$ 严格正。因为在半图内这是可见实场、非正二次势和预加磁腿，[逐腿条带式 (1)](../schur/stripfield.md#有限图)给出
$$
             |m_l(y,n\pm\mathbf1_{j\pm})-m_l(y,n)|\le 1/(2t)
                                                                    \tag{2}
$$
于全部合法移位，两处符号可独立选取。这里用到的磁腿是格点腿，计数次数不要求有界。

对总荷 $\sum_j(n_{j-}-n_{j+})=1$ 的表，置 $q_j^-=n-\mathbf1_{j-},\ q_j^+=n+\mathbf1_{j+}$，$m=m_b,\ B=B_b$，省去 $y$。定义
$$
 \begin{aligned}
  G_j(n)&=\sqrt2\big[
    e^{-u}\sqrt{n_{j-}} B(q_j^-)\partial_j m(q_j^-)
      +e^u\sqrt{n_{j+}+1}B(q_j^+)\partial_j m(q_j^+)\big],\\
  D_j(n)&=\sqrt2\big[
    e^{-u}\sqrt{n_{j-}}\partial_j B(q_j^-)(m(q_j^-)-m(n))\\
       &\hspace{24mm} -e^u\sqrt{n_{j+}+1}\delta_j B(q_j^+)(m(q_j^+)-m(n))\big].
 \end{aligned}
$$
对负指数的整项仍取零。因为 $D_b B_b=0$，有
$$
    \sum_j(G_j+D_j)=D_b(B_bm_b).
$$
因此将来计算 $\langle Y_a^\chi,\sum_j(G_j+D_j)\rangle$ 时，由 (1) 知其与真实 $M_\chi$ 的差恰为
$$
        2\langle P_a^\chi, B_b m_b-B_b(X_g)\rangle .                 \tag{3}
$$
这一项在磁高斯极限下趋零，见下节。$D_j$ 中有两次单步差，可以各用 (2)。不必逐份游程改动相距很远的两个角指标。

## 临界结论

取三维最近邻零场单位球面，任意固定整数 $N\ge3$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取[其周期极限](../../continuity/sphere.md)。$f,g,h$ 为固定非负光滑定标体窗，支在距半格割有固定正定标距离的开侧，按[首穿分割的临界单位](../onset/landing.md#临界应用)除以 $R^3\sqrt{g_R}$，$3/2<\rho<2$ 的宽二荷纪录。下列含割记录的式子采用同文的辅助横向周期柱，先送柱长，再送横向边长，最后送格距。假定 W，沿该纪录的共同子列。对每个固定 $t>0$，
$$
    \boxed{\qquad
       \langle Y_a^\chi,\sum_j(G_j+D_j)\rangle
                   =M_\chi(f,g)+o(1).
      \qquad}                                                       \tag{4}
$$
误差对 $0\le u\le1$ 及真实首段测试一致。

另对割边 $p,j$ 取 $0\le w_{pj}(n,u)\le1$，可看见**所有角计数**，不读可见高斯坐标。要求所有非零列 $j$ 落在预定至多 $R^A$ 条割边中，每份表满足
$\sum_j w_{pj}\le L$ 于所有 $p$。则
$$
 \boxed{\qquad
     \int_0^1\!\!\int\sum_{p,j}
           w_{pj}|Y_{a,p}^\chi G_j|\,d\lambda\,du
              \ \le\ C_{t,A}\sqrt{\frac{L\log(2+R)}R}.
       \qquad}                                                      \tag{5}
$$
此式以热力学上极限理解，且不用 W。尤其可用首穿位置和计数表选择任意 $R^{1-\epsilon}$ 个位置；也可取以首穿边为中心、距离 $R^{1/2-\epsilon}$ 内的全部位置并截于任意预定多项式盒。可再在选中以后保留任何有界的高斯记录筛选。

### 辅助场下的连续能量

下式同样不需 W，且可取 $t=0$，此时只在平衡表上计算。记 $m_l^0=B_l(X_g)/B_l$。由高斯转移有
$$
 \int_0^1\int H_a H_b\sum_j|\partial_j m_b|^2\,d\lambda\,du
                       \le C_t/R .                                  \tag{6}
$$
事实上在每份角计数下都可作可见高斯的 Mehler 演化。用 $Q_u$ 表相关参数为 $e^{-u}$ 的算子，则
$$
 Q_u H_b=H_c,\quad Q_u H_c=H_a,\quad Q_u(H_b m_b)=H_c m_c .
$$
由生成元乘法公式，
$\int H_a H_b m_b^2$ 关于 $u$ 的增量是全部可见高斯梯度的平方积分的两倍。也可将增量写成
$$
         \int H_c(y',n) Q_u(y',dy) H_b(y,n)
                   |m_b(y,n)-m_c(y',n)|^2\,d\lambda(y',n).          \tag{7}
$$
为界增量，取左、右各自的平面实场 $t(z_h+\bar z_h)$。平面场腿展开仍非负。按[相邻两道割的分离](../onset/landing.md#临界应用)，从任一 $u$ 的记录预测右侧 $X_g$，平方积分至多是向右移一格后中心割的值。用的是同一份未归一律，内部角腿可以完全展开后以局部配平记账，法向角计数及可见高斯在各自的割上分开两侧。

移一格后，反射回同一坐标所见的两份辅助窗 $h_1,h_2$ 及目标窗 $g_2$ 至多各平移一格。中心割的值为
$\int H_c(h_1)H_c(h_2)m_c(h_2,g_2)^2$，此处注明相应窗。它与未移动值相差 $O_t(R^{-1})$。确实先把 $h_1$ 换成 $h_2$，用
$$
 \|H_c(h_1)-H_c(h_2)\|_2\lesssim_t R^{-1},
 \qquad \|H_c(h_2)m_c(h_2,g_2)^2\|_2\lesssim_t1 .
$$
第一式把半图差的平方粘回原图，磁窗格差的绝对值用固定包络除以 $R$ 控制。第二式先用条件 Jensen 变成 $X_{g_2}^4$，所需实场指数矩及磁高矩均由磁二点和实根界给出。两窗相同后积分是 $B_c(X_{g_2} e^{t(z_{h_2}+\bar z_{h_2})})$ 的平方范数，再按同一格差换回原窗。上述比较可以先在有限柱上做，随后令柱长趋于无穷。对固定横截面，中心系数按两侧平稳柱的正首向量计算；固定读数时半图积分收敛，条件均值被固定格距的 $\|g\|_1$ 支配，计数尾及实变量尾分别用阶乘和高斯尾。因此同一比较在[柱极限](../onset/landing.md#临界应用)下成立。再送横截面得到指定态，即得 (6)。

### 在旋转前换预测

在中心割，
$$
                   \int B_c^2 |m_c-m_c^0|^2\,d\lambda=o(1).         \tag{8}
$$
这是[共同辅助预测 (3)](../schur/common.md#真面首达)的计数版。说明转用的步骤。在 $B_c^2$ 的支撑内，保留 $H_c$ 的角源展开，只用总正、负次数相同的项，其中已含 $B_c$ 本身。每项为 $B_c(|z_h|^{2k})$ 乘 $t^{2k}/(k!)^2$。把这份非负系数表或 $B_c$ 同自身或对方作内积，在两侧分别放 $X_g$ 的任意固定幂，粘回的就是普通磁矩。
也可直接用三种记录权 $B_c^2,H_c^2,B_c H_c$，不截源次数。各自的两份 $X_g$ 归一后都有同一高斯对极限，因为 W 下可见磁极限与角平面磁极限独立，固定场强由上述实指数矩可传递。前两种记录条件独立同分布，由[条件高斯刚性](../positive/mirror.md#一对条件独立样本)，相应的单侧条件方差在各自律下按二次均值趋于相同常数。用 Cauchy 在 $B_c H_c$ 下同时得到两份条件方差的一次均值收敛。于是两侧 $X_g$ 之差的二阶矩扣除它们以后，得到 $\int B_cH_c |m_c-m_c^0|^2=o(1)$。由 $H_c\ge B_c$ 即有 (8)。

在 (7) 的联合律中，$H_c H_b$ 逐项支配 $B_c B_b$。用 (6) 的 $t$ 和零两版以及 (8)，得
$$
                 \int B_a B_b|m_b-m_b^0|^2\,d\lambda=o(1)
$$
一致于所述 $u$。又 $P_a^\chi=Q_u P_c^\chi$，由[首段的平方支付](../onset/create.md#三个向量)以及条件 Jensen，
$$
          \int |P_a^\chi|^2 B_b/B_a\,d\lambda
               \le\int |P_c^\chi|^2d\lambda\lesssim 1.
$$
对 (3) 用 Cauchy 得到 (4)。

### 可按每份角计数重选位置

令 $W_{l,j}=\sum_p w_{pj} Y_{l,p}$，不带首段筛选。对 (5) 中 $G_j$ 的两个符号分别作 Cauchy，选定符号后在 $q_j^\pm$ 处用 $B_a B_b |\partial_j m_b|^2$。固定 $j$ 时 $n\mapsto q_j^\pm$ 是单射，故这一份由 (6) 和 $B_aB_b\le H_a H_b$ 支付。第二份需估
$$
    \int_0^1\int\sum_j (1+n_{j+}+n_{j-})\, W_{a,j}(n)^2
              \frac{B_b(q_j^\pm)}{B_a(q_j^\pm)}\,d\lambda\,du .
$$
因计数固定，$W_{a,j}=Q_u W_{c,j}$，其中 $w$ 取同一时刻的表。由
$$
   \frac{W_{a,j}(n)^2}{B_a(q_j^\pm)}
       \le Q_u\left[\frac{W_{c,j}(n)^2}{B_c(q_j^\pm)}\right]
$$
及 $Q_u B_b=B_c$，可在积分中把 $a$ 改为 $c$，同时去掉比值。逐份则有
$$
           \sum_j W_{c,j}(n)^2\le L B_c(z_f;n)^2 .
$$
确实 $W_{c,j}$ 逐项非负，每项至多是全部首穿向量 $B_c(z_f)$，总和至多是它的 $L$ 倍。

任一固定割边的 $n_{j+}+n_{j-}$ 在 $B_c(z_f)^2d\lambda$ 下有一致指数矩。乘上其指数只改变这条边的平面强度，粘回后额外因子模有界，两枚磁窗用 Cauchy 即可。故至多 $R^A$ 条候选边的最大计数在此权下积分为 $O_A(\log(2+R))$，得到 (5)。

在 (4) 取有正底的右侧配对，(5) 意味着普通微分若要在任一批只读计数的选点上支付固定份额，每份表上候选数的统一上限至少须达到 $R/\log(2+R)$ 的量级。此处仍有离散项 $D_j$，即使 $j$ 很靠近首穿处，(2) 本身也没有给出全部这类项的无损失上界。
