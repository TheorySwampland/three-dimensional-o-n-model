# 多项式远距的字母乘积保留整盒的一次式

**研究推导，待复核。** 三维临界自由 XY。用[真实窗口](../precision/speed.md#同一参照的距离)的任意磁秩，基点 $Q$ 无非磁三次正底，$q$ 为它的固定字母律。$p_j$ 为相同通道 $K$ 下各层真实字母律。$h$ 为 $Q$ 的磁维数，$d,\mathscr L=\log(e/d)$ 用该页的同一参照。只用到以下结论。

* 所需任意预定的固定倍 $\mathscr L$ 内，$d_j\le C d$，到两端的对数余量为 $\omega(\mathscr L)$，有[相对精度 (1)–(2)](../precision/ratio.md#增长盒上除任意小质量外的双向相对误差)和[整盒配对 (1)](../equator/reverse.md#结论)。各层的一次项均可用第零层的同一枚 $z\in E_Q$，$|z|\le C d$，允许略损余量到某个 $d^{1+c_0}$。事实上相邻层分别做配对，由公共的一层得到两枚 $D_z$ 在每个固定柱上相差 $O(d^{1+c_1})$，取一次单射柱表后叠加即可。
* 给定一层完整报告环时有[平均条件分隔](../relative/matched.md#结果)，两端允许读与各自真格胞相关的细历史和局部报告。

## 结论

固定 $n$， $A_0>0$。取 $\mathscr L$ 的固定倍数以内任意起始层 $j$，$v_i\in\mathbb Z^3$，$|v_i|\le d^{-A_0}$，以及同一字母表上的奇标记 $m_i$，模至多一。对任一整数 $k\ge0$，设
$$
        b^k\le d^{-A_0},\qquad
       \min_{i\ne i'}|v_i-v_{i'}|_\infty\ge 100 T b^k,\qquad
       \max_{i,i'} |v_i-v_{i'}|_\infty
                               \le d^{-\nu} b^k T,
                       \quad T=\lceil\mathscr L^2\rceil .
$$
最后一项只约束终端的几何。取 $\nu>0$ 充分小，有某个 $\xi>0$ 使
$$
 \boxed{\qquad
        \left|(p_j-q-D_z)
                 \left(\prod_{i=1}^n b^{kh}\tau_{v_i}m_i\right)\right|
                                      \le C d^{1+\xi}.
            \qquad}                                                \tag{1}
$$
$\nu,\xi$ 不必随 $A_0$ 改变。可先指定有限个 $n$，随后使用共同的小量。关键在于先将各条腿的单独预测送完，在整段每一步都保持磁幂，最后才合起来比较。

## 单次换律

取 $s$ 为任一所用层，写 $p=p_s,\ p'=p_{s+1}$，细表为 $A$，粗表为 $Y$。对 $q$ 同样用联合律，$D_z$ 也延到此联合实验，先给 $A$ 按 $K$ 平均全部私有数。其 $Y$ 边缘仍为 $D_z$，由[三次提升的特征式](../modulus/packet.md#结论)及整格求和。

在粗格互距至少 $80T$ 的 $x_i$ 处，给细测试 $F_i$，支在 $b x_i+B_{T+b}$，各自满足
$$
             \|F_i\|_\infty\le d^{-C_0},\qquad
             \|F_i\|_{p_*,q}\le C_{p_*}
                            \quad(2\le p_*<\infty).
$$
只需有限多个预定阶。以下所有位置的直径至多 $d^{-C_0}$，增大 $C_0$ 以包住所需常数。令 $D_i=x_i+B_T$，$\widehat D_i$ 为该粗盒所用的完整细胞并，$B_i=E_q[F_i\mid Y_{D_i}]$。记 $B_i^p=E_p[F_i\mid Y_{D_i}]$，$B_i^q=B_i$。对 $P=p,q$，$P'=p',q$ 分别有
$$
       P\left(\prod_i F_i\right)
              =P'\left(\prod_i B_i^P\right)+O(d^N).               \tag{2}
$$
确实每个 $D_i$ 的外部可保留其它各处的全部细读数或其局部粗预测。用完整环逐个换，每次平均费用至多 $C d^{-n C_0}(1+T)^C e^{-cT}$。允许用 $\mathscr L$ 的固定幂乘各阶矩界。以下“任意小余项”均指可预选任意大的 $N$，费用 $O(d^N)$。在先前调用相对精度时一律预留更大的幂，覆盖 $d^{-C_0}$ 的固定次幂和需要的 Hölder 损失。


### 单处的条件核

记 $Z_D=d(D_z|_D)/dq_D$，$E_i=F_i-B_i$，定义
$$
         \Delta_i=E_p[F_i\mid Y_{D_i}]-B_i,\qquad
          L_i^0=E_q[E_i Z_{\widehat D_i}\mid Y_{D_i}].
$$
可在 $Y_{D_i}$ 的一份局部好集上保留 $L_i^0$，其余处置零，所得 $L_i$ 满足
$$
 \begin{aligned}
    \|L_i^0-L_i\|_{w,q}&\le C_w d^N,\\
    \|L_i^0\|_{w,q}+\|L_i\|_{w,q}+\|L_i\|_{w,p'}
                                    &\le C_w\mathscr L^{C_w} d,\\
   \|\Delta_i-L_i\|_{r,p'}&\le C d^{1+\eta_0},\qquad
   \|\Delta_i\|_{w,p'}\le C_w d^{\eta_0}\qquad (1<w<\infty),
 \end{aligned}                                                       \tag{3}
$$
其中 $r>1$ 充分接近一，$\eta_0>0$ 固定。第一、二行都只需预定有限个 $w$。取好集为 $p'_{D_i}/q_{D_i}$ 的对数模至多 $d^{\sigma/2}$，$\sigma$ 如[增长盒比值](../precision/ratio.md)。首两行由[三次得分的有限矩 (2)](../precision/tangent.md#在每个对数盒内取回原矩)、条件 Jensen 和 Hölder 得到，因所有盒只用固定对数幂的半径。

详述末行。在 $\widehat D_i$ 上记 $R=p_{\widehat D_i}/q_{\widehat D_i}$，$H=(R-1)\mathbf1_{\{|\log R|\le d^{\sigma/2}\}}$。用整盒配对和两律的坏集任意小，有
$$
       \|H-Z_{\widehat D_i}\|_{1,q}\le d^{1+c_0/2},\qquad
            \|H-Z_{\widehat D_i}\|_{w,q}\le C_w d^{\sigma_1}
$$
其中 $0<\sigma_1<\min(1,\sigma/2)$。故对某个 $r_0>1$，第一式在 $r_0$ 阶仍保留某个超一次幂。乘 $E_i$ 再作条件平均也在某个 $1<r<r_0$ 保留超一次。事实上 $B_i$ 有给定 $F_i$ 的全部固定矩上盖。粗好集上
$$
          \Delta_i=\frac{q_{D_i}}{p'_{D_i}}\,
                      E_q[(R-1)E_i\mid Y_{D_i}].
$$
将 $R-1$ 换为 $H$ 时，在粗好集的一阶损失任意小，且该条件误差的模至多 $C d^{-C_0}$，因为 $E_q[R\mid Y_{D_i}]=p'_{D_i}/q_{D_i}$。故在任意预定阶仍可取任意小。前系数与一的差至多 $C d^{\sigma/2}$。细好集上对 $H$ 用模界，粗坏集上对 $\Delta_i$ 用 $2d^{-C_0}$ 和任意小的概率，得到 (3)。同样每个 $B_i$ 在 $p'$ 有共同各固定矩上盖。

### 参照方向在同一步的分解

还要证明
$$
       D_z\Big(\prod_i F_i\Big)
        = D_z\Big(\prod_i B_i\Big)
           +\sum_i E_q\left[L_i^0\prod_{l\ne i} B_l\right]
                                               +O(d^N).              \tag{4}
$$
具体在同一细粗实验中将 $F_i$ 展开为 $B_i+E_i$，先对每一项用 $D_z$ 的细层整格和式。不含 $E_i$ 的一项已经是右边首项。考虑含有 $E_i$ 的项。$U_3 z$ 在某个固定 $p_0>1$ 阶有指数层尾，由[一格表示 (1)](mark.md#三次势有一格内的表示)和[局部条件平均 (5)](../modulus/label.md#后验的局部性)。实际上 $p_0=2$ 可用，先取 $V$ 在某个 $2+\epsilon$ 阶是由[各阶核收缩 (4)](../relative/variation.md#整格势在所有有限矩的谱尾)。只取略低于二阶亦已足够。

整格和先截到半宽 $d^{-C_2}$，以各处的共同大盒为心，$C_2$ 在 $N,C_0,n$ 以后充分大。其外的总费用为 $O(d^N)$，由[逐层去低后的两端衰减](../precision/tangent.md#由有限柱检出同参距离)的证明，尾有 $C d^{-C'}|x|^{-3-\epsilon'}$，$\epsilon'>0$。这是在求有号总和的绝对收敛尾，不把 $\|U_3 z\|_1$ 直接按无限多格累加。截断内每份插入可换成半宽 $T$ 的条件平均，再截幅到 $e^{c_2 T}$，$c_2>0$ 充分小。损失由上述矩、指数尾及 $F_i,B_i$ 的模界支付，仍是任意小项。

若插入中心离 $b x_i$ 至少 $b T/2$，则 $E_i$ 一项可用外侧资料下的中心化消掉。确实给出 $Y_{D_i}$，在 $D_i$ 的内半部有完整环，其内有 $F_i$，其外有此次插入及其余各处全部细粗读数。平均误差由 $e^{-cT}$ 乘上上述模界和截幅支付，$c_2$ 先取得足够小。若有两枚以上 $E_i$，至少其中一枚可如此消掉。

只剩一枚 $E_i$ 且插入靠近它时，给出 $Y_{D_i}$，用外半部的完整环把包含插入的 $E_i$ 与 $\prod_{l\ne i}B_l$ 条件分开。再把这份条件平均补回全部插入，即可写成
$$
        \sum_x E_q[E_i\,\tau_x U_3z\mid Y_{D_i}]
                         = E_q[E_i Z_{\widehat D_i}\mid Y_{D_i}]
                         =L_i^0 .
$$
等式对局部输出盒逐项配任意模一测试，用 $D_z$ 的定义及 $\widehat D_i$ 上的共同私有通道即可。补回远处项乘其余各处有界因子后仍有任意小总误差，按前述相同的中心化与外尾证明。故 (4) 成立。

## 一条腿的完整传播

将 $v_i$ 的母胞位置依次记为 $x_i^a=\pi^a(v_i)$，$0\le a\le k$。当前细层 $s=j+a$，输出中心 $x_i=x_i^{a+1}$。固定一条腿，省去 $i$，定义三个线性算子
$$
   C_a F=b^h B^q,\qquad C_a^p F=b^h B^p,\qquad
        J_a F=b^h E_q[(F-B^q)\widetilde Z_{\widehat D}\mid Y_D].
$$
这里 $B^q,B^p$ 对当前输入 $F$ 使用本页 (2) 的定义。$\widetilde Z$ 为 $Z$ 截幅到 $[-d^{-1},d^{-1}]$。由[得分高矩](../precision/tangent.md#在每个对数盒内取回原矩)，当 $\|F\|_\infty\le d^{-C_0}$ 时，$J_a F$ 与 $b^h L^0$ 在任意预定 $q$ 矩中差为任意小余项。该处的 $L^0$ 是 (3) 之前定义的未截断版。因 $z$ 在内部反号下不变，三种算子都保持反号奇空间，$J_a$ 的上确界算子范数至多 $2 b^h d^{-1}$。

记 $H_a=C_a^p-C_a$。由 (3) 的证明，对任意 $\|F\|_\infty\le d^{-C_0}$ 有
$$
         \|H_a F\|_{w,q}
                \le C_w d^{\sigma_1}\|F\|_{w,q}+O(d^N),
                         \qquad 1<w<\infty .                      \tag{5}
$$
具体在粗好集上换为 $(R-1)$ 的细好集部分，只对 $E_q[|F|+|B^q|\mid Y_D]$ 取 $w$ 阶，坏集用相对精度和模界。在 $\|F\|_{w,q}\le C_w\mathscr L^{C_w}$ 于所需各阶时，还有
$$
 \begin{aligned}
         \|J_a F\|_{w,q}&\le C_w d\mathscr L^{C_w},\\
         \|(H_a-J_a)F\|_{r,q}&\le C d^{1+\eta_0},
                           \qquad r>1 .
 \end{aligned}                                                      \tag{6}
$$
第一式只用条件收缩和得分各阶。第二式即 (3) 在粗好集上换回 $q$ 后的估计。坏集上对 $H_a$ 用模界、对 $J_a$ 可用模界或第一式。允许稍减 $\eta_0$ 吸收任意预定多项式对数损失。

从同一枚已平移的初始标记出发，迭代
$$
 \begin{aligned}
       f_{a+1}&=C_a f_a,& f_0&=\tau_v m,\\
       g_{a+1}&=C_a^p g_a,& g_0&=\tau_v m,\\
       u_{a+1}&=C_a u_a+J_a f_a,& u_0&=0 .
 \end{aligned}
$$
所有输入上确界均为 $d$ 的固定负幂以内。确实前两行各步至多乘 $b^h$，第三行展开后每项只用一次 $J$。对 $0\le a\le k$，存在 $\eta_4>0$ 使
$$
 \boxed{\begin{aligned}
      \|f_a\|_{w,q}+\|g_a\|_{w,q}+d^{-1}\|u_a\|_{w,q}
                            &\le C_w\mathscr L^{C_w},\\
       \|g_a-f_a\|_{w,q}&\le C_w d^{\sigma_1/2},\\
       \|g_a-f_a-u_a\|_{r,q}&\le C d^{1+\eta_4}.
 \end{aligned}}                                                      \tag{7}
$$
只需对任意预定的有限个 $w>1$。同一结论在本层的实际律上成立，由局部相对精度与各模界立即得到。


证明 (7)。对任一参照子段 $C_{a:r}=C_{a-1}\cdots C_r$，用[各矩保留磁幂 (6)](predict.md#允许换成一项具有任意给定矩的局部输入)。输入为奇，范数只付 $C_w(1+T)^h$ 和任意小余项。故 $f$ 具有第一行的上盖，$u$ 展开后逐项用 (6) 首式也具有相应的上盖。在
$$
             g_a=f_a+\sum_{l<a} C_{a:l+1} H_l g_l
$$
中用相同的子段估计及 (5)。$g$ 的最大 $w$ 阶范数在右边的系数至多 $C_w k(1+T)^h d^{\sigma_1}=o(1)$。吸收后再用一次此式，得到前两行。

最后置 $e_a=g_a-f_a-u_a$，有
$$
              e_{a+1}=C_a e_a+H_a e_a+
                                 H_a u_a+(H_a-J_a)f_a .
$$
最后两项在 $r$ 阶有共同超一次幂，分别用 (5) 与 $u$ 的上盖，以及 (6) 次式。在 $r$ 阶用同一最大值吸收，即得第三行。这一步需要小于二的指数上亦保留 $b^{-h}$ 的真实传播幂。

## 只在终端合并

对各条腿恢复下标 $i$。沿实际链和参照链分别使用 (2)，得到
$$
 \begin{aligned}
      b^{knh}p_j\left(\prod_i \tau_{v_i}m_i\right)
                    &=p_{j+k}\left(\prod_i g_{k,i}\right)+O(d^N),\\
      b^{knh}q\left(\prod_i \tau_{v_i}m_i\right)
                    &=q\left(\prod_i f_{k,i}\right)+O(d^N).
 \end{aligned}
$$
另由 (4)，
$$
 \begin{aligned}
       b^{knh}D_z\left(\prod_i \tau_{v_i}m_i\right)
          &=D_z\left(\prod_i f_{k,i}\right)
               + \sum_i E_q\left[u_{k,i}\prod_{l\ne i}f_{k,l}\right]
                       +O(d^N).
 \end{aligned}                                                       \tag{8}
$$
确实每次对含 $D_z$ 的那一项用 (4)，此前已经产生的一次项只作 $q$ 的普通预测 (2)。新的一次项将 $b^h L_i^0$ 换成 $J_a f_{a,i}$，在 $q$ 各预定矩中损失任意小，故恰合成 $u_{a+1,i}$ 的递推。所有在本节**合并以前**的近似都可取任意高幂，即使乘 $b^{knh}$ 仍有任意预定的剩余幂。(7) 中的固定超一次幂只在下面终端用。

在 $p_{j+k}$ 下展开 $\prod_i g_{k,i}$。含至少两项 $g-f$ 时，其中一项用 (7) 第三行和第一行，得 $r$ 阶 $C d\mathscr L^C$，再一项用第二行的高矩，余下各用第一行高矩。单项增量由 (7) 第三行换成 $u_{k,i}$，精度仍是超一次。整个终端所读在直径 $C T d^{-\nu}$ 内，$\nu<\tau/2$。对含一项 $u$ 的乘积，用[增长盒精度](../precision/ratio.md#增长盒上除任意小质量外的双向相对误差)换至 $q$ 仍有超一次余量。因此与 (8) 中的全部新增项相消。

剩下的是
$$
             (p_{j+k}-q-D_z)\left(\prod_i f_{k,i}\right).
$$
取到模 $d^{-\eta_5}$ 截断，$\eta_5>0$ 充分小。[整盒配对](../equator/reverse.md#结论)给 $C d^{1+c_0-\eta_5}(1+C T d^{-\nu})^M$，取 $\nu$ 充分小。去尾在两份律分别用 (7) 的充分高固定阶。对 $D_z$，先用[得分二阶多项式上盖](../precision/tangent.md#在每个对数盒内取回原矩)，再以乘积更高矩去尾。故总误差为 $O(d^{1+\xi})$，证明 (1)。

这里 $k,\mathscr L$ 虽可同时增长，要求的每一份矩、报告规则及谱门槛均在取 $d\downarrow0$ 以前固定。所需窗口的倍数允许依赖 $A_0,n$。最小间距门槛以真格上的几何分隔支付，终端直径的限制仅用于最后的强配对。
