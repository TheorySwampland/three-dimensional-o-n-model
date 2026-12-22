# 对固定法向排除终点以前的单侧步列

**研究推导，待复核。** 三维临界自由 XY。普通开链 $\mu_{w b}$ 取总质量 $G(w-b)$，结果在有限自由盒上先取穷竭上极限。令 $R$ 沿一列二进长度趋于无穷。要求有 $\kappa>0$ 和任意小的固定二进比例 $d$，使
$$
          s=dR,\qquad g_s\ge\kappa X_s/s^3                         \tag{1}
$$
在本列充分大时成立，门槛可依赖 $d$。例如在[非高斯复返列](../recurrence/strict.md#非高斯复返场的盒质量指数严格超过一)上，向内无穷多次有 $\log_2(X_s/X_{s/2})>1/2$，由外半壳质量和轴向对数凸性即可。记 $a_R=X_R/R^3$。

固定 $0<\delta<1$ 和坐标单位方向 $e$，可带任一符号。设 $w$ 在 $Q_{2R}$ 外。则
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}\limsup_R
        \sup_{w\notin Q_{2R}}
         \frac1{X_R}\sum_{b\in Q_R}
               \mu_{w b}\big\{ e\cdot(z-b)\le\epsilon R\
                \text{ 对所有步列位置 } z\in b+Q_{\lfloor\delta R\rfloor}
                           \big\}=0 .
 \quad}                                                             \tag{2}
$$
这里的限制涵盖靠近终点的**全部**步列位置，允许中间反复出盒。若只限制从 $b$ 反读至离开小盒为止的位置，或者只要求未打到一片有限平面，不能直接套用 (2)。以下不用 Wick、二荷或自然时间标记。法向不作随机倾斜。

## 进入前方半盒以后，向后换端

设当前格胞 $C$ 边长 $s$ 满足 (1)，停止于第一次进入 $c_C+Q_{Ks}$ 的步，$K$ 充分大固定，暂不读这步时间。给定前缀以后用[半盒实验](../recurrence/displace.md)的弱端桥概率 $\mathbb P_C$，活动点为 $u$，初始图为 $J$，终点 $b$ 在 $C$ 内等权求和，$h_y=F^J_{uy}$，$H_C=\sum_{b\in C}h_b$。旧筛选只用给定的这个前缀和 $C$。在本节平移中心至零并取 $e=e_1$。

令 $t$ 在 $[-s/16,s/16]$ 上均匀，独立于真实链。取前方区域
$$
 U_t=\{t\le z_1\le3s/8,\ |z'|_\infty\le3s/8\},\qquad
 A=s e_1/4+Q_{\lfloor s/32\rfloor}.
$$
点和半径按格胞取整。$A$ 在 $U_t$ 深处，由[内区平均下界 (3)](../recurrence/displace.md#未动盒内的终点比较)，$\mathbb P_C\{b\in A\}\ge a>0$，$a$ 只依赖 $\kappa$ 和模型。指定 $0<\alpha<1/100$，稍后固定，取后方薄带及小盒
$$
 B_t=\{t-2\alpha s\le x_1\le t-\alpha s,\ |x'|_\infty\le s/8\},
       \qquad Y_x=x+4\alpha s e_1+Q_{\lfloor\alpha s/8\rfloor}.
$$
从 $u$ 继续读至首次进入 $U_t$ 的步，记到达位置为 $z$，暂不读该次停留。对 $b\in A$ 必有此步。写 $p$ 表此时图的半径，$h'_y=F^p_{zy}$，$H'(A)=\sum_A h'_y$。$U_t$ 内部完整。由该页[小盒链比较 (5)](../recurrence/displace.md#一次停止同时比较三个终点窗)的同一证明，
$$
        \min_{y\in Y_x}h'_y\ge c_{\alpha,\kappa} s^{-3}H'(A)
                         \qquad(x\in B_t).
$$
$Y_x$ 全在 $U_t$ 内，距边界至少 $\alpha s$。令 $g_*=g_{\lceil6\alpha s\rceil}$。若 $x\in B_t$ 满足
$$
                \#\{y\in Y_x:F^p_{xy}\ge g_*/4\}
                                         \ge |Y_x|/2,               \tag{3}
$$
则
$$
                         h'_x\ge c_{\alpha,\kappa}s^{-3}H'(A).       \tag{4}
$$
这里 $x$ 在 $U_t$ 外，不要求未动。用[双份开迹二访](../../switch/background.md#定理)，在 $z\to x$ 的迹上只计 (3) 的合格 $y$。把 $x,z$ 的端腿半径乘到测度上，去掉 $x$ 的外腿半径后，合格点与 $x$ 的自旋二点至少为 $g_*/4$。按[平均值下界](../interior/trial.md#一条相反方向的平均值不等式)以各自旋二点的倒数计访问次数，用 Cauchy 得
$$
               h'_x\gtrsim \frac{g_*}{X_s}
                                   \sum_{y\text{ 合格}}h'_y .
$$
为核对半径因子，也可先不乘 $x$ 处外腿，最后乘回 $p_x$，二访分母的自旋二点下界 $g_*/(4p_x)$ 恰消去该因子。$Y_x$ 中各行和至多 $CX_s$。由 $g_*\gtrsim \kappa X_s/s^3$ 得 (4)。

## 短探针的损失可在层高上平均

记 $\mathcal B_t$ 为 $B_t$ 中不满足 (3) 的点。则
$$
         \mathbb E_{t,C}\mathbf1_{\{b\in A\}}
                         |\mathcal B_t|\lesssim_\kappa \alpha^2 s^3 .
                                                                    \tag{5}
$$
初始 $F^J_{xy}\ge g_*/2$，由[自由内盒比较](../speed/arm.md#在入盒后作三角)。沿实际读步每个 $F^p_{xy}$ 只减。令 $q$ 为整链读完后的剩余半径。坏点在 $Y_x$ 上的平均损失 $F^J_{xy}-F^q_{xy}$ 至少 $g_*/8$。对每个 $x$，$Y_x$ 不依赖 $t$，且 $\Pr_t\{x\in B_t\}\lesssim\alpha$。所以改用整链损失后可去掉 $b\in A$ 并先平均 $t$。依[有限图共轭四点式 (2)](../interior/adaptive.md#一个有限图不等式)，
$$
   \mathbb E_C[F^J_{xy}-F^q_{xy}]
                 \lesssim X_s (h_x+h_y)/H_C .
$$
对 $x$ 求和、$y$ 于 $Y_x$ 平均，右侧至多 $C X_s$，因为 $Y_x$ 在 $C$ 内且所用位移共用。于是 (5) 左侧至多
$C\alpha X_s/g_*\lesssim_\kappa \alpha^2s^3$，末步用[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。选 $\alpha$ 充分小，使 $b\in A$ 且 $|\mathcal B_t|\le |B_t|/4$ 的概率至少 $a/2$。此选择先于下一层尺度。

## 先前碰到过的小胞

以 $r<s$ 分割 $C$，$D(x)$ 为含 $x$ 的子胞。设 $Kr\ll\alpha s$。在上面的 $z$ 停止处再删去所有已进入过 $c_{D(x)}+Q_{Kr}$ 的 $x\in B_t$，含此次到达。记删去的集合为 $\mathcal V_t$。对剩下的每个合格 $x$，换成终点 $x$ 后必有以下事件，记作 $J_{D(x)}$，
$$
   \text{在 }\tau_{D(x)}\text{ 以前有某步 }v\in C,\qquad
                    v_1>(c_{D(x)})_1+\alpha s/2 .
$$
因 $v=z$ 即符合。$J_D$ 只由子胞 $D$ 与读到 $\tau_D$ 的步列决定。将 (4) 对[无指定终点的停止测度](../clock/active.md#截止到任一前缀)积分并平均 $t$。当 $|\mathcal V_t|\le|B_t|/4$ 且 $|\mathcal B_t|\le|B_t|/4$，至少有 $c\alpha s^3$ 个合格可用点。各 $t$ 下都是唯一的首次进入，故换出的总质量不超过发生 $J_D$ 的质量。得到
$$
   \mathbb P_C(J_{D(b)})\ge p_*
      -C_{\alpha,\kappa}\mathbb E_{t,C}
               \left[\mathbf1_{\{b\in A\}}\frac{|\mathcal V_t|}{|B_t|}\right],
                 \qquad p_*>0 .                                    \tag{6}
$$

现在回到原始完整图，乘回 $H_C$ 和给定前缀的权，允许乘任何 $[0,1]$ 中的旧筛选。只在右边误差项放掉旧筛选。每个 $x\in B_t$ 离 $A$ 至少 $cs$，与原始 $w$ 也至少相距 $cs$。故对任一真实 $b\in A$，由[全图小盒命中 (1)](../transport/box.md#由最大相关界控制普通桥的小盒命中)，
$$
       \limsup_{\rm box}
         \int\mathbf1_{\{x\in\mathcal V_t\}}\,d\mu_{w b}
            \lesssim_K (r/s)\,g_{\lfloor c' s\rfloor}
            \lesssim_K (r/s)(R/s)^3 a_R .
$$
这里只需整条链经过 $x+Q_{(K+2)r}$。最后一步用 $X_s\le X_R$。对 $B_t$ 内各点和 $t$ 作平均，再对 $C$ 及 $b\in A$ 求和，后两者合计至多 $C R^3$ 项。

## 选择不等长的层级

从 (1) 选 $s_i=d_iR$，$d_i$ 严格递减。$d_1$ 充分小使起始各胞在 $Q_R$ 内、$K s_1<R/4$、$s_1<\delta R/4$。可将 $Q_R$ 改成边长 $2R$ 的半开格胞，边界层误差 $O(X_R/R)$。逐次取下一项使
$$
          K d_{i+1}\ll\alpha d_i,\qquad
                        (d_{i+1}/d_i)d_i^{-3}\le 2^{-i} .
$$
只需满足 (1) 的比例任意小。对每个固定步数先送格距到零。以 $P_i$ 表在 $s_i$ 尺度入步以前已保留的质量，即以真实终点所在的各级胞，依次要求此前各次的 $J_D$ 均未发生。由嵌套性，这样的旧筛选在 $\tau_{C_i}$ 时均已确定。$P_1\lesssim X_R$，(6) 及其后的误差估计给
$$
 \limsup_R P_{i+1}/X_R
       \ \le (1-p_*)\limsup_R P_i/X_R+C\,2^{-i}.
$$
这里可先对有限盒取上极限并在原始外端取上确界。故右侧随 $i\to\infty$ 趋零。对固定 $i$，取 $\epsilon\ll\alpha d_i$，(2) 内的事件要求前 $i$ 次 $J_D$ 均未发生。即证 (2)。
