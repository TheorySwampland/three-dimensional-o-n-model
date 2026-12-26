# 只在零散半径有柱界时的积分热对

**条件推导，待复核。** 三维临界零场自由 XY，$\beta_c=\beta_\chi$。本页在每个选定的母尺度 $R$ 单独计算，不要求所有半径的标准柱曲率有统一上界。升温的同列极限见[零散尺度上的热磁流](sparse-flow.md)。

## 一列尺度的条件

取 $1/2<\Delta_0<1,\ 0<D_0<2$。下文 $\delta>0$ 取得充分小，取法只依赖这两个数。选择 $R\to\infty$，对每个 $R$ 给一张可用半径表 $\mathcal G_R\subset[1,R]$，含 $1,R$。令 $w_U(s)=\max(1,U/s)$，要求
$$
 \begin{aligned}
   &\text{每个 }1\le s\le R\text{ 有 }s_\pm\in\mathcal G_R
               \text{ 满足 }
     c s w_R(s)^{-\delta}\le s_-\le s\le s_+
                                     \le C s w_R(s)^\delta,\\
   &\mathcal T_{\lfloor l/B\rfloor}\le C
                  \qquad(l\in\mathcal G_R,\ l\ge 2B),\\
   &h(l)\le C p_R(R/l)^{D_0}\qquad(l\in\mathcal G_R),\qquad h(1)=1,\\
   &v_s/v_R\le C (R/s)^{\Delta_0}\qquad(1\le s\le R).
 \end{aligned}                                                       \tag{1}
$$
这里 $B\ge 2^{16}$ 是固定整数，$\mathcal T$ 为[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，$h$ 为[自由盒预测](collar.md#结论)，$v_s^2=X_s^c/s^3$。对有限小半径约定使用固定常数。无磁测试时不用最后一行。只对每个母尺度规定一个实际热单位 $T_R=R^3p_R$，不要求两个可用母尺度间有统一比例。

例如当 $D_0>2\Delta_0$ 时，可取
$$
            p_R=\max_{l\in\mathcal G_R}(l/R)^{D_0} h(l)
                 \ \lesssim\ v_R^2 R^{-\sigma}
                    \qquad(\sigma>0).
                                                                    \tag{2}
$$
确实[真实正边界二荷](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#结论)和[一阶热预测 (5)–(6)](unit.md#一阶热预测的上界)给 $h(l)\lesssim (W_{l/4}^+)^{2+\eta}$。在可用半径，一臂磁化 $W_{l/4}^+\lesssim v_l$ 只用半径 $\lfloor l/B\rfloor$ 的柱界及固定倍率的盒和比较。由临界红外 $v_l\lesssim l^{-1/2}$ 得 $h(l)\lesssim v_l^2 l^{-\eta/2}$。取 $\sigma\le\min(D_0-2\Delta_0,\eta/2)$ 即得。此时 $T_R^{-1}\gtrsim R^\sigma/X_R^c$。

## 局部参数

对当前行 $R$ 内的任意 $U\le R$，只在证明中定义
$$
         P_U=p_R(R/U)^{D_0},\qquad
         V_U=v_R(R/U)^{\Delta_0},\qquad
         \rho_U=\rho\,w_R(U)^{-\alpha},\qquad
         M_U=M\,w_R(U)^\lambda .
$$
$P_U,V_U$ 是上盖单位，并不声称它们是尺度 $U$ 以前选用的真实数值。选
$$
    \max(0,2D_0-3)<\kappa<\kappa_*<1,\qquad
    \lambda(\kappa_*-\kappa)>8\delta,\quad
    \alpha>4\lambda+4\delta ,
$$
且令
$$
       D=D_0+\alpha+4\delta<2,\qquad
       2D-\kappa<3,\qquad \Delta=\Delta_0+2\delta<1 .
$$
若需缩小 $\alpha$ 以用于其它条件，可先固定 $\kappa,\kappa_*$，再取足够小的 $\alpha,\lambda,\delta$。取 $M$ 很大，$\rho$ 很小。温度参照的 $P_U$ 始终满足 $P_U\gtrsim U^{-D_0}$。

按[积分热对的局部估计 (2)](block.md#局部解析估计与二阶响应)定义 $D_{G,U}$，其中 $p_U$ 换为 $P_U$。允许在指数中另有一枚实标量磁窗乘复参数 $\zeta$，磁窗取 $(U^3 V_U)^{-1}$ 乘有界表和，热表及磁表都在 $Q_U$，各表逐项至多一。不变的真空二次减除只对热表使用。原图取全格或保留 $Q_{100U}$ 的临界自由盒，允许外部任意 $|a|\le1$ 的有限记录。则
$$
                 |D_{G,U}|\le2\qquad(|t|,|\zeta|\le\rho_U).
                                                                    \tag{3}
$$
下文给出归纳。任意固定倍数 $U\le A R$ 也可按同样证明使用，超过 $R$ 的可用半径可按固定倍率补充，各常数允许依赖 $A$。具体若需在一个更大的半径使用局部接线或局部删边，只需把切口分成固定个尺度 $R$ 的小片。$h(l)$ 在 $R\le l\le A R$ 用壳 Jensen 再切出 $Q_{4R}$，不超过 $C_A h(R)$。

## 分离热对的估计

设尺度 $U$ 以下已有 (3)。在 $U$ 处按[二进扫描](block.md#将全部极近对分成矩形)选中标签对，分组阈值 $M_U$。一对内部距离记为 $s$，第三近半径记为 $r$，有 $s\le C r/M_U$。对两端都没有被外收缩的热对，需要在两个选中小盒中用原位表独立求和，再在一份远壳上预测。两小盒均含在半径 $u\asymp s$ 的共用小盒里，$u<U$，两权的总格体元为 $O((s/U)^6)$。

以下估计中，只在**可用半径**作局部分盒及外壳预测，故即使每盒损失一个常数，其 $N$ 盒乘积也只有 $C^N$。若需要在小于某半径 $x$ 的固定比例处取可用半径，就在该比例处取 (1) 中的较小端。对 $Q_{4l}$ 的切口将每片分到尺度 $\lfloor l/B\rfloor$，距其它保留读数至少固定倍数 $l$，故[多盒预测](pair.md#用自由盒一阶范数预测多个标签)仍统一成立。所有低于固定格数的检验可用原变量直接估计。

* 若 $r/s\ge C_0 w_R(s)^{2\delta}$，可选外预测尺度 $l\ge c r w_R(r)^{-\delta}$，不超过 $r$ 的充分小固定比例。另把热表支撑扩大到可用半径 $u^+\lesssim s w_R(s)^\delta$，$l\ge1000u^+$。根据[两个可用端点 (2)](../shell/checkpoint.md#两个端点)，$T(Q_{u^+},\partial Q_l)\le C\sqrt{u^+/l}$，可对删边图补边。故[局部二阶响应 (3)](block.md#局部解析估计与二阶响应)中只用平方根，也给
  $$
         \mathcal N_l\big(S_u(f)S_u(g)-\mathbb E_c S_u(f)S_u(g)\big)
                 \le C\rho_u^{-2}(u^+/l)^{\kappa_*}.
  $$
  这里支撑扩大只在角曲率上使用，表仍用 $P_u$。所需位移一格的边端及外切口可先把 $u$ 加倍再取可用半径，常数不变。有限差分只要求 $\kappa_*<1$。把剂量换回 $U$ 后，各矩形体元之外的代价至多
  $$
          C \rho_U^{-2}\, w_U(s)^{2D_0+2\alpha}
                    (s/r)^{\kappa_*} w_R(s)^{2\delta}.
  $$
* 若 $r/s<C_0 w_R(s)^{2\delta}$，直接分开真空常数和两单标。在 $s$ 的小固定比例以下分别取可用壳，每标代价不超过 $C w_U(s)^{D_0}w_R(s)^{2\delta}$。两项均可在任何更大分盒的共同图上支付，真空常数本身也有同一上界。补入 $(s/r)^{\kappa_*}$ 至多再损 $C w_R(s)^{2\delta}$。这一分支逐点估计即可。

用 $w_R(s)=w_R(U)w_U(s)$ 对 $s\le U$，两种代价都被
$$
       C\rho_U^{-2}\,
          w_R(U)^{6\delta} M_U^{-(\kappa_*-\kappa)}
                   w_U(s)^{2D-\kappa}w_U(r)^\kappa                  \tag{4}
$$
上盖。每批精确矩形无需重复计数，其余位置仍取固定代表。

## 其余标及归纳

跨组热真空配对在尺度 $s$ 的两小壳给 $C w_U(s)^{2D_0}w_R(s)^{4\delta}$，因 $s\gtrsim r/M_U$ 可按[森林表](pair.md#一条很短的子边)将一份 $d$ 次幂交给其根，$d$ 取 $\max(3/2,D,2\Delta)<d<2$。组内只余单枚热或磁标时，在其第三近半径的固定比例下取可用尺度。未曾入组选中的单标需再先缩小 $M_U$ 倍。因此除表中距离因子外，每个标签至多付
$$
                           C M_U^4 w_R(U)^{4\delta}.
$$
未收缩热磁、磁磁取彼此距离 $s$ 的小比例下的可用壳，按 $D+\Delta<3$、$2\Delta<3$ 支付。这里用到 $W_l^+\lesssim v_l$ 的只有可用半径。整份森林与[原父标计数](pair.md#把额外代价留给父标)相同，$d+1<3$，$2+\kappa<3$，且 $2D-\kappa<3$，所有指数仍有共同 $L^q$ 余量。

在参数半径 $\rho_U$ 上，(4) 中两枚 $t$ 抵消 $\rho_U^{-2}$，余下
$$
               C w_R(U)^{6\delta} M_U^{-(\kappa_*-\kappa)}
                          \le C M^{-(\kappa_*-\kappa)} .
$$
其余每枚标签的参数与额外费用之积至多 $C\rho M^4$。森林的通用常数与 $M,\rho$ 无关。于是先取 $M$ 充分大，再取 $\rho$ 小，使每枚折合后的代价至多 $1/4$。按[整系数估计 (6)](block.md#归纳闭合)求和便得 (3)，有界小尺度以未成组情况作起点。需要多个热或磁方向时可用总表及极化。

固定 $U=R$ 或其固定倍数，(3) 的归纳已闭合。即使把实际母尺度参数取成任意有界复数，逐项估计仍只在小热对上用较小尺度已证的 (3)。因此有[整函数系数和矩形截断](block.md#恢复任意剂量与磁窗)的全部估计。真实分母的正下界同样成立。具体在边长 $\eta R$ 的小胞，实际热幅降到 $O(\eta^{3-D_0})$，比 $\rho_{\eta R}=\rho\eta^\alpha$ 更小，固定足够小 $\eta$ 即可。跨面配对在子边长 $s$ 处至多付原来的 $w_R(s)^{2D}$，$D<2$ 保证可和。

分离普通点核需要的反射范数只用正物理尺度的盒。此时可用半径与所需盒径之比有固定下界，所以[一阶预测解析图](pair.md#用自由盒一阶范数预测多个标签)仍成立。消去热键方向时只需 $p_R^{-1}\lesssim R^{D_0}$。故所有紧支热表、磁读数和归一实参数局部导数可在母尺度的同一列传极限。
