# 任意前缀的二点误差只有终点预测的秩一方向

**研究推导，待复核。** 固定任意有限 $N\ge2$，一列有限零场铁磁球面图，取[弱外腿定量比较](../unmarked/extra/weak.md)的实轴单位及记号。$w,f\ge0$，原图二点 $G$ 满足 $G(f,f)=1$、$G(w,f)>0$，$d=1-\langle X_f^4\rangle/3\to0$。按 $w\to f$ 的无场普通桥概率读路径，整个起端响应可以任意小。记终点为 $b$，$\mathcal H_\tau$ 为不预读将来的前缀资料，$q_\tau$ 为当前剩余平方半径，$q_*$ 为走完时的表。

取固定有限个实窗 $|g_j|\le f$，可随图变化，列入 $f$ 自己。对其线性组合 $g$ 记
$$
          L_\tau(g)=\mathbb E\left[\frac{g_b}{f_b}
                                    \ \middle|\ \mathcal H_\tau\right] .
$$
只在 $f_b>0$ 取值。桥未结束时，若当前活动点为 $x$，则
$L_\tau(g)=V_{q_\tau}(x,g)/V_{q_\tau}(x,f)$。普通二点记作 $V_q$，各端含当前实际半径。

## 结论

以 $a_\tau$ 记 [首个负根绝对值的倒数](single.md)，变量为 $s=t^2/2$、磁窗为 $f$。无根时取零。依概率有
$$
 \boxed{\quad
       \sup_\tau
       \left|V_{q_\tau}(g_i,g_j)-G(g_i,g_j)
                         -a_\tau L_\tau(g_i)L_\tau(g_j)\right|\to0 .
           \quad}                                                   \tag{1}
$$
还可同时在该有限维参数空间的每一紧集上读一轴磁配分，
$$
    \left\langle e^{X_g}\right\rangle_{q_\tau}
       =e^{G(g,g)/2}\left(1+\tfrac12 a_\tau L_\tau(g)^2\right)
                                                    +o_{\mathbb P}(1).
                                                                    \tag{2}
$$
可用复系数，$G$ 按双线性延拓。对任意实系数另有统一的限制
$$
      \sup_\tau
          \left(a_\tau L_\tau(g)^2-\frac{2}{N}G(g,g)\right)_+
                                                   \longrightarrow0  \tag{3}
$$
依概率成立。所以上冲若沿一批前缀不小，该处剩余终点预测必须对原图的磁能量范数有界。对任意有限个候选窗，可在看到当前前缀以后选用其中一枚。三、四分量已有 $a_\tau$ 一致趋零，此页的用处在五分量及以上。

## 所有终端子窗的预报

对 $g\ge c f$，$|g|\le C f$，$c>0$，在桥未结束时定义
$$
    P_\tau(g)=\langle e^{X_g}\rangle_{q_\tau},\qquad
    Q_\tau(g)=
          \frac{\langle X_x e^{X_g}\rangle_{q_\tau}}{V_{q_\tau}(x,g)} .
$$
对 $g$ 的倍数 $t g$，第二式分母含 $t$，在 $t=0$ 按连续延拓读。按[末图配分的条件公式](../amplitude/transverse.md#精确的后验与两条解析界)，
$$
       L_\tau(g) Q_\tau(tg)
          =\mathbb E\left[\frac{g_b}{f_b}
                   \left\langle e^{t X_g}\right\rangle_{q_*}
                                       \ \middle|\ \mathcal H_\tau\right].
                                                                    \tag{4}
$$
因为按 $g_b/f_b$ 换终点后，给定前缀的新桥正是当前图上的 $x\to g$ 桥。在原桥终止后可令 $Q_\tau=P_\tau$。

由[弱腿之后全部固定阶磁矩](../unmarked/extra/weak.md#结论)，(4) 右边把末图配分换为 $e^{t^2G(g,g)/2}$ 的每个固定 Taylor 系数误差，在取条件期望以前的一次范数趋零。对绝对误差的条件期望用极大不等式，再除以 $L_\tau(g)\ge c$，得 $Q_\tau(tg)$ 的各固定系数在全部前缀上一致恢复高斯值。$t$ 的二次、四次就使其负根倒数的平方和一致趋零。因此按[单根证明](single.md#证明)及 $V_{q_\tau}(g,g)\le C^2V_{q_\tau}(f,f)$，有
$$
      P_\tau(tg)
           = e^{t^2 G(g,g)/2}\big(1+t^2 A_\tau(g,g)/2\big)
                                      +o_{\mathbb P}(1),\qquad
            A_\tau=V_{q_\tau}-G .                                   \tag{5}
$$
误差在 $t$ 的每个固定复紧集和全部前缀上一致。有限图当前的两点逐项非负，$V_{q_\tau}(f,f)$ 由[同窗结论 (1)](single.md#任意分量只可能漏掉一个首根)依概率一致有界。只用 $g=f$ 先得此项，再用于一般 $g$。

## 复源对数导数

下面固定一列样本、未结束前缀和图，使上述收敛在 $f$ 附近的可数稠密实系数表上成立。若所求一致概率结论失败，先取违例子列，再逐步要求有限张表上的小误差，就能选到这样的违例样本和前缀。取子列使有限参数表上的 $G,V_{q_\tau},L_\tau,a_\tau$ 收敛，极限分别写 $G_0,V_0,L,a$，令 $A=V_0-G_0$。

对复窗 $z$ 在有界系数集，$P_\tau(z)$ 一致有界，由展开正性放大至 $P_\tau(C f)$ 即可。这也适用于
$$
            M_\tau(z)=\langle X_x e^{X_z}\rangle_{q_\tau}
                                            / V_{q_\tau}(x,f) ,
$$
此时放大到 $C Q_\tau(C f)$，由单腿交错不超过 $C P_\tau(C f)$。故取正规族极限，(4)、(5) 给出的系数在实开集唯一确定全部极限，得到
$$
     P(z)=e^{G_0(z,z)/2}(1+A(z,z)/2),\qquad
     M(z)=e^{G_0(z,z)/2} L(z).
$$
尤其 $L(f)=1$，$A(f,f)=a$。对每个实 $g$，$|P(\mathrm i t g)|\le1$。若 $G_0(g,g)=0$ 得 $A(g,g)=0$。否则在全部 $N$ 色上沿同一实窗取特征函数，用内部旋转，逆 Fourier 后是协方差 $G_0(g,g)I$ 的高斯密度乘
$$
        1+\frac{A(g,g)}{2G_0(g,g)}
                   \left(\frac{|y|^2}{G_0(g,g)}-N\right).
$$
由非负性得 $0\le A\le (2/N)G_0$ 作为二次型。这里对 $g$ 不限正负。

还须识别 $A$ 的方向。对每个实 $g$、$t\in\mathbb R$，令 $z=f+\mathrm i t g$。由[球面实轴的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，
$$
              \operatorname{Re}( M_\tau(z)\overline{P_\tau(z)})\ge0 .
$$
确实先给所有格点添严格正的第一轴实场，在活动点加同向复变量，稳定多项式的根在左半平面，故对数导数实部非负。乘回模平方后取极限并撤场即可，活动点的实际半径因子非负。这个写法不需要极限配分处处非零。

若 $L(g)=0$，极限中的 $L(z)=1$，所以最后一式给
$$
                   1+\tfrac12 A(f,f)-\tfrac12 t^2 A(g,g)\ge0
                                  \qquad(t\in\mathbb R).
$$
于是 $A(g,g)=0$。由半正定性 $A$ 消去 $\ker L$，故 $A=a L\otimes L$。这证明未结束时的 (1)–(3)。终止后的式子由末图恢复及 $a_*\le\sqrt{d_{q_*}(f)}$ 得到。

例如对非负子窗 $0\le g\le f$，若 $G(g,g)=o(1)$ 而某一前缀 $L_\tau(g)$ 仍大于固定正数，则该处 $a_\tau$ 必趋零，按 (3) 的概率意义理解。沿同一固定有限表，同时有所有当前二点低于原图的部分趋零。尚未从这个秩一限制排除中途一段在整个表上有能量有界的非零终点预测。
