# 一侧二次荷源的首根交错与当前图另开桥的时间

**研究推导，待复核。** 普通磁场的[单个首根](../spur/single.md)也控制另一份读数。读实际桥到一个前缀，在此时的余图上重新开一条两端都取终窗的桥。它在每一份全空间钟上的平均占用相对初图只能上冲，上冲至多为磁方差上冲乘原桥后段的条件时间的两倍。这里不需要在停点和时钟之间放反射面。

## 结论

取三维零场最近邻单位球面，固定有限 $N\ge3$，偶周期磁化率端点和该温度的周期热力学极限，W 及[全色追加](../nullcone/full.md#结论)所用的宽二荷纪录与共同子列。先热力学后格距。磁端用 $\sqrt2s^1$ 和体窗单位，时间除以 $m_R=R^3 b_R$。给非负非零光滑紧支体窗 $w,f$，在普通 $w\to f$ 桥归一概率下工作。$\sigma$ 是随意一个未读完的真实前缀，允许切开一次停留，$\mathcal H_\sigma$ 不预读终点。令 $y$ 是活动位置，$q$ 是此刻的剩余平方半径。对全空间任意固定非负光滑紧支 $v$，记
$$
 \begin{aligned}
    B_q(v)&=\int L(v)\,d\mu^q_{f,f},&
    C(v)&=\alpha\int v(x)(G*f)(x)^2\,dx,\\
    M_\sigma(v)&=\mathbb E[L_{\sigma,\tau}(v)\mid\mathcal H_\sigma],&
    d_\sigma&=\big(V_q(f,f)-G(f,f)\big)_+ .
 \end{aligned}
$$
$\tau$ 是原桥的终止时刻，$V_q$ 是当前单色二点，$G$ 是磁核极限。左上为新桥的**未归一**时间，左下为原桥余段的**条件平均**时间。有
$$
 \boxed{\quad
       -o_{\mathbb P}(1)\le B_q(v)-C(v)
                 \le 2 d_\sigma M_\sigma(v)+o_{\mathbb P}(1)
          \quad\text{对全部前缀一致}.
       \quad}                                                       \tag{1}
$$
$M_\sigma(v)$ 一致紧。因此在 $d_\sigma\to0$ 的任何一批前缀上，当前图另开桥的一访时间恢复 $C(v)$。例如 $N=3,4$ 时可同时用全部前缀。在[牛顿平台的任一固定盒首达](level.md#结论)也可用任意有限 $N\ge3$。$w$ 可以改取 $\delta_{x_R}/\sqrt{g_R}$，$x_R/R\to x$。不要求 $b_R/g_R$ 有正底。

## 有限图的两种活动腿

用当前图的实际半径，置 $z_i=\sqrt{q_i}(s_i^1+\mathrm i s_i^2)$，于是
$\langle z_i\bar z_j\rangle_q=V_q(i,j)$。将格点权 $\phi_i=v(i/R)/m_R$ 记在二次荷源
$$
              D=\sum_i\phi_i z_i^2
$$
中。对 $\gamma\ge0$ 及复数 $h,b$，设
$$
    E_q=\exp\{\gamma D+h z_f+b\bar z_f\},\qquad
    P_q(h,b;\gamma)=\langle E_q\rangle_q.
$$
这里 $h,b$ 只乘同一列 $f$。由荷数平衡及配对正性，$P_q$ 在 $\gamma,h,b$ 的系数非负，常数项一。以 $q_*$ 表原桥读完后的平方半径，$W=V_q(y,f)>0$，$\mathbb E_\sigma$ 表条件期望。则
$$
 \boxed{\begin{aligned}
    Q_q(h,b;\gamma)
       &:=\frac{\langle z_y E_q\rangle_q}{bW}
                       =\mathbb E_\sigma P_{q_*}(h,b;\gamma),\\
    S_q(h,b;\gamma)
       &:=\frac{\langle \bar z_y E_q\rangle_q}{W}
        =\mathbb E_\sigma\big[(h+2\gamma b L_{\sigma,\tau}(v))
                                         P_{q_*}(h,b;\gamma)\big].
 \end{aligned}}                                                     \tag{2}
$$
第一式在 $b=0$ 连续延拓。事实上从 $z_y$ 出发只能接负磁端。一枚 $\bar z_y$ 可以直接接正磁端，或接到一处二次荷源，那里另一根正腿必须再接负磁端。前两类都走完整条 $y\to f$ 桥。末类是同一份桥在标出的一枚时刻断开，二次源两枚标签可交换，故乘二。所有其它腿仍在共同扣量后的图上。这就是[实际时间的切口](../traceaxis/active.md#普通链的绝对时间)。特别
$$
                 P_q(th,tb;\gamma)
                     =1+t^2\{hb V_q(f,f)+\gamma b^2 B_q(v)\}
                                                     +O(t^4).       \tag{3}
$$

## 保留稳定性与两种符号

从[两种独立荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)出发，原变量为 $p_i z_i+r_i\bar z_i$。在 $p=-\mathrm i x,\ r=-\mathrm i u$ 后，插入 $\exp(\gamma D)$ 正是算子
$$
                  \prod_i\exp(-\gamma\phi_i\partial_{x_i}^2).
$$
每个因子保持实稳定性。对多项式分解为
$(1-\sqrt{\gamma\phi_i/n}\,\partial_{x_i})^n
 (1+\sqrt{\gamma\phi_i/n}\,\partial_{x_i})^n$
再令 $n\to\infty$ 即可，两种一阶操作都用单变量对数导数的虚部符号。通过原逼近时也可先固定 $n$ 再令 $n\to\infty$，因为在真实有限图上各自旋有界，最后的操作仅是在积分内乘有限项的乘积，其极限在源的紧集上一致。这说明带二次源的配分和源导数仍同取稳定多项式极限。逼近的原变量系数仍非负，每项总磁次数为偶数。

因此对固定 $h\ge0,b>0$，$P_q(th,tb;\gamma),Q_q(th,tb;\gamma)$ 作为 $s=t^2$ 的函数有[单标签交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)，
$$
 \begin{aligned}
    P_q &=e^{c s}\prod_j(1+\lambda_j s),\qquad
    Q_q =e^{c s}\prod_j(1+\mu_j s),\\
    &\lambda_j\ge\mu_j\ge\lambda_{j+1}\ge0 .
 \end{aligned}                                                       \tag{4}
$$
确实取 $z_y$ 的一次偏导，用实稳定多项式的对数偏导沿上述一维限制读交错。偶式偏导后为奇式，除去 $t$ 后在 $s$ 变量读两列根。零源坐标可先从锥内逼近，或直接作边界特化，常数项非零。原变量下偏导的线性系数为 $bW$，因为两枚磁腿已有一正一负，不能再放同号二次源。有限逼近中用相应的常数归一。两式所留的指数前因子相同，理由同所引交错式。

还须用**另一种**偏导。对 $\Re h,\Re b>0$，有
$$
                   \Re(S_q\overline{P_q})\ge0 .                     \tag{5}
$$
给各处正、负两表各添小正量，在 $r_y$ 上读对数偏导。该变量的根均在闭左半平面，故实部非负。乘回模平方再撤小正量即得。此处没有对带单侧二次源的配分使用混号两腿的逐项正关联。

## 从末图传回的两份系数

记 $G_0=G(f,f)$，$C=C(v)$。末图满足
$$
             P_{q_*}(h,b;\gamma)
                   \simeq \exp(G_0 hb+\gamma C b^2) .               \tag{6}
$$
此处先逐个固定系数，误差在原桥概率的一次范数趋零，乘全程 $L(v)$ 后也成立。为核对，将系数按 (3) 中两类接法写成
$$
 P_{q_*}=\sum_{j,k\ge0}\frac{(hb)^j(\gamma b^2)^k}{j!k!}
          \int\prod_{\ell=1}^k L_\ell(v)\,
                        d\Pi^{q_*}_{j+k}.
$$
$\Pi^{q_*}_{j+k}$ 是在末图上追加 $j+k$ 条 $f\to f$ 指定普通桥，前 $k$ 条各用一访。每枚正磁腿及每枚二次荷源各接自己的负腿，负腿的排列数恰消去其阶乘。按[全色追加](../nullcone/full.md#结论)，无标记的桥给 $G_0$，一访的桥给 $C$，在旧桥上先取绝对误差。若乘全程 $L(v)$，先截断，尾项用原桥及追加桥的固定阶时间高矩，见[真时间的高阶界](../offdiagonal/separate.md#真实时间的高阶界)。

对于真点起端，将整路及追加桥一起按[平移](level.md#平移给出的整条路)移成固定小邻域内的光滑起窗。追加公式容许看过整条旧桥再用有界筛选，所以对固定有限网格的平移参数仍可用。要从网格换回实际平移，所有时钟、磁窗误差都由网格间距乘固定非负包络控制。原桥终窗及追加桥窗同样平移，全部正误差积分由包络下固定阶高矩控制，参考 $G_0,C$ 不变。原桥质量趋于 $(G*f)(x)>0$，由两点收敛或同一平移即得。这里用平移只传递 (6) 及真实时间高矩。

把逐系数的绝对误差以及它乘 $L(v)$ 的量放进条件期望，鞅极大不等式使 (2) 给出
$$
 \begin{aligned}
      Q_q(h,b;\gamma)&\simeq e^{G_0 hb+\gamma C b^2},\\
      S_q(h,b;\gamma)&\simeq
              (h+2\gamma b M_\sigma(v))e^{G_0 hb+\gamma C b^2}.
 \end{aligned}                                                       \tag{7}
$$
这次 $\simeq$ 为逐系数、全部前缀一致依概率。$M_\sigma(v)$ 由全程时间条件期望控制而一致紧。$d_\sigma$ 一致紧且 $V_q(f,f)-G_0=d_\sigma+o_{\mathbb P}(1)$，见[未加二次源的结论](../spur/single.md#证明)。

## 反号活动腿给出上界

允许在读完前缀后取 $0\le\gamma\le1$，使 $\gamma B_q(v)$ 一致有界。取任何一列图与前缀，使 (7) 的每个固定系数误差趋零，普通磁窗的上述结论成立，并且
$$
      d_\sigma\to d,\qquad \gamma\to\gamma_0,\qquad
       \gamma M_\sigma(v)\to m,\qquad
       \gamma(B_q(v)-C)\to A .
$$
对固定 $h\ge0,b>0$，由 (4)、(7) 的前两个非常数系数可知
$\sum_j\mu_j^2\to0$。所以 $P_q$ 去掉一根以后的根参数平方和趋零，剩余各参数之和加指数系数与 $Q_q$ 的一次系数相差至多 $\mu_1$。用 (3) 得
$$
 \begin{aligned}
         \lambda_1&\to d hb+A b^2,\\
         P_q(h,b;\gamma)&\to
                e^{G_0 hb+\gamma_0 C b^2}(1+d hb+A b^2).
 \end{aligned}                                                       \tag{8}
$$
取 $h=0$ 得 $A\ge0$。也可用 (4) 的两份一次系数直接读出有限图式 $B_q(v)\ge\mathbb E_\sigma B_{q_*}(v)$。

(8) 也给复 $h,b$ 的紧集一致收敛，因为系数非负，可用较大的正实参数控制正规族。$S_q$ 一样收敛到 (7) 的右边极限。为说明尾项，在正实参数下 $S_q(th,tb;\gamma)/t$ 的常数项为 $h+2\gamma b M_\sigma(v)$。同一交错用 $\bar z_y$ 作偏导，故其在 $t\ge0$ 的值至多是此常数项乘 $P_q(th,tb;\gamma)$。若常数项为零，用增大 $h$ 后的上界即可。于是用 (7) 的逐系数结论得所称收敛。

现将 (8) 和 (7) 代入 (5)，消去非零指数的模平方，
$$
        \Re\left[(h+2m b)
                     \overline{(1+d hb+A b^2)}\right]\ge0 .
$$
令 $h$ 为固定正实数，$b$ 由右半平面趋于 $\mathrm i t$，得到
$$
                    h\{1+(2dm-A)t^2\}\ge0
                                   \qquad(t\in\mathbb R).
$$
因此 $A\le2dm$。

先取 $\gamma=1/(1+B_q(v))$。若 $B_q(v)$ 在全部前缀上不紧，就可在 $d_\sigma,M_\sigma(v)$ 一致有界及上述误差趋零的样本上选一列 $B_q(v)\to\infty$ 的前缀。此时 $A=1,m=0$，矛盾。紧性得证后再以 $\gamma=1$ 用同一子列论证，得到 (1)。

上界还留下真实后段的条件时间。在随机层若已预知即将有大跳，未据此控制大跳以前的时间，也未由此排除首根上冲。
