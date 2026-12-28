# 更换起层时同一非磁坐标的严格二阶精度

**原格推导，待复核。** C134 只用[慢速窗口](../activation/slow.md#结论)的上盖。保留 $d\to0$，$L=\log(\mathrm e/d)$，$\rho=2\gamma$，$w\le C d^{\gamma+\eta}$，$\eta>0$。每处在所需任意固定倍数 $L$ 内可有自己的共同正驻定参照，实际磁律均趋于同一基点 $Q$，相应字母律距参照至多 $d^{1-o(1)}$。余量除 $L$ 趋于无穷。本页不使用单枚的任何下界。

对同一个原格时刻 $t$，可选任意一个合格起层，实际格胞原格边长为 $p$，有 $R=e^t/p$，$d^{-\alpha_-}\lesssim R\lesssim d^{-\alpha_+}$。取一个充分小的共同紧段 $0<\alpha_-<\alpha_+\le 2\alpha_-$。所有投影使用同一实际定标、同一远壁，改变充分远的末端时保留高幂精度。以下固定径向 $\theta$，支撑半径充分小，不随起层改变。用以下任一组原始局部输入 $(B_i,A_i)$。
* [C114 (1)](mark.md#计数和权) 的指示，$B_i=A_i=H_i$。
* [C133 (1)](regroup.md#两种尺度的代表) 的 $B_i=\widehat r_i,\ A_i=\widehat A_i$。

每组都要按下文的共同精度选择，具体输入可不同。写
$$
 \begin{aligned}
       X_s&=R_s^3 B_0,\qquad
       Z_s=X_s-\tfrac12R_s^3 A_0\sum_{j\ne0}\theta(j/R_s)A_j,
                        \qquad R_s=e^s/p,\\
       z_{h,s}&=\lambda_{h,s}Z_s,\qquad g_s=(\lambda_{3,s}R_s^3 A_0)^{\otimes2},
                   \qquad e_s=P_{\rm x}z_{3,s}.
 \end{aligned}
$$
这里 $s$ 是原格对数时刻。$P_{\rm x}$ 投到全部非磁三次实对称层，含激发。每组定义时可先沿本起层固定一段，再比较所得的 $e_t$。用 $O_\star$ 表 $O(d^{2\gamma+c})$，$c>0$ 可随有限次运算减少。

## 结论

对于任两组输入，允许用不同的起层、局部规则和正驻定参照，有
$$
            \boxed{\qquad e_t^{(1)}-e_t^{(2)}=O_\star .\qquad}     \tag{1}
$$
因此在固定 $l$ 的任意两时刻可以各自选取起层及输入，仍有
$$
 \boxed{\quad
   e_{t+l}=P_{\rm x}T_3(t,l)e_t+
               \mathcal N_{t,l}(e_t\otimes e_t)+O_\star ,
        \quad}                                                     \tag{2}
$$
其中
$$
 \begin{aligned}
    \mathcal N_{t,l}(u\otimes v)
        &=-\tfrac12 e^{3l}P_{\rm x}\lambda_{3,t+l}
             \int(\theta(e^{-l}x)-\theta(x))
                     W_3(t)u\,\tau^*_{e^t x}W_3(t)v\,d^3x,\\
    \mathcal N_{t,l}&\longrightarrow
                          -2\pi l\,P_{\rm x}\mathcal C .
 \end{aligned}
$$
只在实对称三次输入上读最后一行。收敛本身不附幂。若使用基点代替实际的 $\mathcal N_{t,l}$，另付 $o_l(|e_t|^2)$。严格幂误差可以直接求和，累计长度 $d^{-c/2}$ 以内的这些误差之和仍小于二阶，未估计沿矩阵传播后的放大。

## 不需要单枚归一的各步

按 [C117](cost.md#留出的正幂) 的顺序，$\alpha_+$ 用在所有计数费用，$\alpha_-$ 用在所有尺度分离及高带截止。各轨道取同一组用于比较的真实正环带，可依轨道。正环的 $b=\log K$，$J=\lceil3yL/b\rceil$，早端步数取 $n_0=\lfloor\alpha_- L/(12b)\rfloor$。选 $\kappa>0$ 足够小，再取 $0<y\ll\lambda\ll\kappa$，其余指数仍按 C117。可以任取足够小的预定 $\epsilon>0$，以下各处所用精度可提前再缩小。对 $s$ 取 $t+ib$ 及其任意固定整数步平移，$-2n_0\le i\le J$，由 [C115 (2)、(4)](shell.md#单枚的整份系数) 的证明有
$$
 \begin{aligned}
      |z_{3,s}|&\le C d^{\gamma-\epsilon},\qquad
       |P_{\rm m} z_{3,s}|+m(Z_s-X_s)\le C d^{2\gamma-20\alpha_+},\\
      \sum_{h\ne3}|z_{h,s}|&\le C d^{\gamma+2\kappa},
           \qquad |g_s-e_s^{\otimes2}|\le C d^{2\gamma+2\kappa}.
 \end{aligned}                                                       \tag{3}
$$
首行的 $\epsilon$ 可按该处从 $d^{-2\xi}$ 初壁的原估计预留，合并权用 $d^{-10\xi}$。末项只须另估 $R_s^3|\lambda_{3,s}(B_0-A_0)|\le C R_s^3 d^{\gamma+1/4}$。给定单点先取模的 $m_{cR_s}(R_s^3|A_0|)$ 也至多 $C d^{\gamma-\epsilon}$，对 $|A_0|$ 直接作同一证明。这里从不用 $|z_{3,s}|$ 与某个下界的比值。

[C118 的两次壳递推](nested.md#所得的有限递推)、[C119 的行](readout.md#结论)和 [C120 (3)–(6)](drift.md#将能量三和两枚的乘积分开) 在取投影以前均适用。给出所需的统一性。
* 首先 $r^+_O$ 的二阶展开分别用 [C114 (3)](mark.md#恢复少量磁腿) 和 [C133 (4)](regroup.md#仍能读正向测量)。两侧所用 $r_O^+$ 是完全相同的原格行。所需的 [Ac5](../activation/forward.md#改进同一个正转移) 及 [Ga7](../gas/filter.md#结论) 只用窗口上盖。在有窗口余量时可同时固定全部几何及所需幂。
* C118 的 $X_s,Y_s$ 允许一次、二次用不同的输入，$g_s$ 始终来自二次的 $A$。准确恒等式不变，$g_{s+b}=T_3(s,b)^{\otimes2}g_s$。两枚靠近磁腿时先预测磁腿，舍去其模界后用 $|A|$，与非负指示情形给同一估计。只读分离处时用 (3) 的单枚逼近。C119 的首层估计对有号 $B,A$ 只取绝对值，真一阶、两枚费用由 C133 (1) 同样给出。
* 所有行在改成连续位置积分后都可以用同一份。一次项对字母网的所有 $p^3$ 个原格平移平均后使用原格格距，磁腿碰到的整簇只在 $p_s$ 的准确坐标上保留对输入的依赖。两枚来源的离散相对位置换成体积积分，误差按 C118 (6)、C119 的两位置计算，即使最小 $R_s$ 改为 $d^{-\alpha_-/2}$ 仍有 $O_\star$。各段、最外截断、微小删球均用同一无量纲几何，$\mathcal U_s,\mathcal V_s,\mathcal W_s$ 用相同的 $n_0$，只保留相对原格时刻及真实点表。各份微壁的宽度和 $p$ 可以不同，离开相碰处就按真实点词还原。
* C120 (4) 在此使用 $O_\star$ 版本。该式以前的取样只用 [C119 (1)](readout.md#结论) 及 C120 (3) 的严格幂，系数变化乘 (3) 上盖仍有严格余量。若在固定平移间冻结 $O(J)$ 份读数，速度上界是 $C d^{\gamma+\eta}$，所有 $L$ 的固定幂可吸收。这里不调用该页最后的 $o(a^2+w)$。

## 一份只读真实表的有限方程

在 C120 (4) 的 $n$ 变量应用该文的谱投影多项式 $\mathcal P(\mathsf E)$，仅取 $n=0$ 的值，不再作差。设 $s_i=t+ib$，则
$$
 \left.\mathcal P(\mathsf E)\,r_O^+(t+nb)\right|_{n=0}
         = \sum_{i<J}D_i^* z_{3,s_i}+\mathcal H_t g_t+O_\star ,
                  \qquad\|\mathcal H_t\|\le C d^{-\kappa/6}.         \tag{4}
$$
确实投影不动 $(z_3,g)$，其它各项用该页的 $J_h,J_*,J_{**}$。$H$ 和 $J_{**}$ 至多 $C d^{-\kappa/10}$，$D_i^*=L_i|_3+M_iJ_*$，传回 $g_t$ 只乘 $d^{-o(1)}$，所有 $J$ 份可用给出的上盖。投影多项式只由实际图读出的有限矩阵决定，可用同一个。左端对任一组从同一固定细层取样，所得值与细层无关。

将各 $z_{3,s_i}$ 用 C118 (2) 换回 $z_{3,t},g_t$，每步矩阵 $T_3$ 及其逆均可取 $K^{\epsilon'}$ 的上盖，$\epsilon'$ 在 $O_\star$ 的幂后取够小。壳源和余项传至 $i$ 的代价至多 $C(1+i)K^{3\epsilon'i}$，再用 $\|D_i^*\|\le C K^{-5i}$ 求和。因此 $g_t$ 的新行仍有 (4) 的上盖。作用在 $P_{\rm m}z_{3,t}$ 上的系数至多 $C J d^{\gamma/2-o(1)}$，由 [C120 (6)](drift.md#归一行在基点的极限) 和换算交叉块给出。以 (3) 舍去此项，再以 (3) 末式换去 $g_t$。所得方程是
$$
       Y_O(t)=D_O(t)e_t+H_O(t)e_t^{\otimes2}+O_\star ,\qquad
       D_O(t)=\sum_{i<J}D_i^*T_3(t,ib)P_{\rm x}
                          \longrightarrow c_{+,O}e_O^{\mathsf T}.
                                                                    \tag{5}
$$
$Y_O$ 表 (4) 左边。极限由 C120 (7) 及几何尾，因该式的证明只在基点按物理标签取值。$c_{+,O}>0$。此处 $\|H_O(t)\|\le C d^{-\kappa/6}$。

还需三次激发行。用 [C132 的低层测试](excited.md#在低层图外读取有界插入)，在有限个 $s=t+l$ 处展开 $Z_s$。这次不丢弃 $\mathcal U_sg_s$，也不将壳源送到基点。按 C129 (3)，各行均只多一份共同有界的 $g_t$ 系数。固定步的 $z_h$ 按 C115 (3) 的换算保留壳源的实际位置积分，误差仍为 $O_\star$。由此得到
$$
        \sum_h J_h(t)e^{l((3-h)1-M_h(t))} z_{h,t}
                                   +V_l(t)g_t=O_\star ,
                       \qquad \|V_l(t)\|\le C_l .
$$
各 $J_h$ 及 $M_h$ 冻结时只损 $O(d^{\gamma+\eta/2})$ 乘 (3)。按 [C116 采样](sample.md#有限维分开各个频率) 取一附近的投影，舍去三次磁输入，另得
$$
             0=J_3(t)e_t+H_0(t)e_t^{\otimes2}+O_\star ,
                                      \qquad \|H_0(t)\|\le C .      \tag{6}
$$
这里 $J_3(t)|_{\rm hi}$ 有一致有界左逆，$J_3(t)|_{\rm bot}\to0$。上述两份有限方程连同左边和各系数在两次读取中完全相同，误差各自计费。

## 同时求逆与继续换算

叠置 (5)、(6) 的行，记左侧为 $Y$，线性及二次系数为 $D,H$。$D$ 有完整非磁层上的共同有界左逆 $B$。于是任意两份 $e_t$ 的差满足
$$
         |e_t^{(1)}-e_t^{(2)}|
           \le C d^{\gamma-\epsilon-\kappa/6}|e_t^{(1)}-e_t^{(2)}|
                         +O_\star .
$$
吸收即得 (1)。甚至可取完全不读起层字母的近似
$$
       e_t=B Y-BH(BY)^{\otimes2}+O_\star ,                          \tag{7}
$$
因为 $BY-e_t=O(d^{2\gamma-2\epsilon-\kappa/6})$，二次项再代一次误差有严格幂。该近似中的整数截断和环带精度仍可依赖本次窗口，未对不同精度的采样矩阵作逐项比较。

在两时刻可先取同一细层，必要时将共同紧段略加大。按 C115 (3) 保留三次壳的真实点积分，二次输入可用 $e_t^{\otimes2}$ 至 $O_\star$，$P_{\rm m}z_{3,t}$ 给非磁输出另有近半阶的交叉费用。得 (2) 首式。固定分离壳上真格极限按 C115 的立体角积分给末式，再由 (1) 换任一合格起层。若 $\theta$ 也改变，三次坐标可相差一份二阶壳常数，因此 (1) 保持同一 $\theta$。
