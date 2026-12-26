# 两侧热数据对小恒源幂律的约束

**研究定理，推导待复核。** 采用[三质量比较](bracket.md)，$m=h_*$，$\sigma=c_e^2 w_{t+}$，$g_t(h)=G(t,hn)$，$a_t(b)=A(t,bn)$。本页给出实际临界磁响应的充分条件。需要的输入全在无磁源的热轴上，未证明原 GG 存在满足这些输入的参数。

## 幂次夹逼

在某个实质量 $t$，设有 $\alpha,\beta,q>0$，对一切充分小的 $u>0$，
$$
       m(t-u)\ge c\,u^\alpha,\quad
       \sigma(t+u)\ge c\,u^\beta,\quad
       P_0(t-u)+P_0(t+u)-2P_0(t)\le C u^q .                        \tag{1}
$$
可取 $P_0=P$。也允许 $P_0=P-R$，前提是 $P(s)+g_s(h)-R(s)$ 在所用质量邻域及零源附近联合凸。则
$$
             q\le 2\alpha+\beta .
$$
若 $\beta<q$，则
$$
    \boxed{\qquad
       c' h^{2q/(q-\beta)}\le g_t(h)\le C' h^{q/\alpha}
                                    \qquad(0<h\ll1).
          \qquad}                                                  \tag{2}
$$
上界只需第一和第三个假设，另可总与 Maxwell 上界取小者。下界只需第二个假设和 $P_0(t)+P_0(t+2u)-2P_0(t+u)\le C u^q$。

确实在 $P_0$ 上减去 $t$ 处一条支撑直线后，得到非负函数，(1) 使它在 $[t-2u,t+2u]$ 上至多 $C' u^q$。在 $t-u,t+u,t+3u$ 用[半宽乘留数 (2)](bracket.md#全局比较)得 $c u^{2\alpha+\beta}\le C' u^q$。若只在小磁源带假设联合凸性，可把半宽截成 $c u^\alpha$。这证明指数约束。

在[热差分上界 (1)](bracket.md#全局比较)取 $u=(2h/c)^{1/\alpha}$，两端只需源 $2h$ 和零。下界取 $u=\eta h^{2/(q-\beta)}$，得
$$
          g_t(h)\ge (\tfrac14 c\eta^\beta-C'\eta^q)
                                     h^{2q/(q-\beta)}.
$$
固定足够小的正 $\eta$ 即可。若还满足 $q>\alpha$，取共轭得
$$
      c'' b^{q/(q-\alpha)}
               \le a_t(b)\le C'' b^{2q/(q+\beta)}
                    \qquad(0<b\ll1).
$$
因为 (2) 的下界保证 $m(t)=0$，小密度的共轭只需在小源带取。若仅有下界一侧输入，仍有 $a_t(b)$ 的上界。

## 指数匹配的转折区域

设 $q=2\alpha+\beta$。则 (1) 中三项都达到了各自的阶，具体有
$$
 \begin{aligned}
          m(t-u)&\asymp u^\alpha,\qquad
          \sigma(t+u)\asymp u^\beta,\\
   P_0(t-u)+P_0(t+u)-2P_0(t)&\asymp u^q .
 \end{aligned}                                                     \tag{3}
$$
两份磁量的反向界由上节的同一乘积式和另一份量的正下界得到。若只用小磁源，可先将半宽截在一固定小正数，所得上界趋零，故截断最终无效。热差分的下界由 $u/3$ 处的同一估计给出，因为扣去支撑直线后各端点的非负值都被所写二阶差分控制。

此外令 $p=q/\alpha>2$。有
$$
   \boxed{\qquad
       g_{t+u}(h)\asymp u^\beta h^2+h^p,\qquad
       a_{t+u}(b)\asymp
                \min\{u^{-\beta}b^2,b^{p/(p-1)}\}.
        \qquad}                                                     \tag{4}
$$
在所有 $u,h,b$ 充分小且非负时成立，包括不同速度趋零。$u=0$ 时按右极限约定。沿质量较低一侧，
$$
 \begin{aligned}
    g_{t-u}(h)&=0 &&(h\le c u^\alpha),\\
    g_{t-u}(h)&\asymp h^p &&(h\ge C u^\alpha),\\
    a_{t-u}(b)&\asymp u^\alpha b+b^{p/(p-1)} .
 \end{aligned}                                                     \tag{5}
$$
后一式不需要避开过渡区域。

证明 (4)。下界用质量序、(2) 及 $\sigma(t+u)$ 的全源强凸下界。上界在 $h\ge u^\alpha$ 时，用[中点上界](bracket.md#全局比较)于 $t+u$，低端取 $t-C_0 h^{1/\alpha}$，$C_0$ 足够大。低端能容纳 $2h$，于是只付 $O(h^p)$。$0<h<u^\alpha$ 时再用[整数倍增幅 (3)](../guard/moderate.md#整数增幅)于已经取得热力学极限的 $g_{t+u}$，得
$$
            g_{t+u}(h)\le4 h^2 u^{-2\alpha}g_{t+u}(u^\alpha)
                            \le C h^2u^\beta .
$$
这一步使二次界保留在任意更小的剂量。共轭上界逐个使用两份磁下界。反向在共轭中取 $h=\epsilon_0\min(u^{-\beta}b,b^{1/(p-1)})$，$\epsilon_0$ 固定充分小即可。

在 (5)，零段由 (1) 给出，磁压强上界由质量序。在 $u\le\eta h^{1/\alpha}$，令 $\xi=\eta h^{1/\alpha}$，中点取 $t+\xi$，低端取 $t-u$，高端取 $t+2\xi+u$。由[中点下界](bracket.md#全局比较)知
$$
        g_{t-u}(h)\ge \tfrac14 c\xi^\beta h^2-C'\xi^q
                        \ge c' h^p
$$
只须预先固定 $\eta$ 充分小。取共轭时，可把 $h$ 分在 $[0,Cu^\alpha]$ 和其右侧，充分大的固定带外按凸性给出统一正的斜率下界。于是得到 (5) 的密度上界。密度下界用 (3) 和质量序分别取最大即可。

## 真实切态的响应

在 (3) 的条件下，假定 $q>1$ 且 $R$ 为零或可微。对任意固定 $C_1$，当 $|s-t|\le C_1u$、$|h|\le C_1u^\alpha$，任取源 $hn$、质量 $s$ 下的切态 $\mu$，均有
$$
          |B_\mu|\le C_2 u^{q-\alpha},\qquad
               0\le r_\mu-P'_-(s)\le C_2 u^{q-1}.                 \tag{6}
$$
这里 $B_\mu$、$r_\mu$ 是[局部热场和磁通的均值](selection.md#导数公式)。第一式由 (4) 和邻点差商。第二式下界用[热场序](domination.md#结论)。若 $R=0$，上界由 $P(s)+g_s(h)$ 关于质量的右侧步长 $u$ 的差商及 (1)、(4) 得到。使用一般扣除时，若 $R$ 可微，用联合凸性作用于扣去 $R$ 后的函数，支撑斜率仍为 $r_\mu-R'(s)$，同样得到 (6)。

指定 $|B_\mu|\le C_1u^{q-\alpha}$ 亦有第二式。因为 (4)、(5) 的压强下界迫使全部支撑源都在 $|h|\le C_3u^\alpha$ 内，具体在 $h=C_3u^\alpha$ 有 $g_s(h)/h>C_1u^{q-\alpha}$，取 $C_3$ 足够大即可。按[热增量的 Wasserstein 公式](../gauge/border.md#不只比较均值)，(6) 的热上界也给任意固定组光滑紧支热窗的联合律与同质量左真空间的 $W_1$ 上界乘相应测试常数。

热增量在这一质量尺度上还不能处处更小。固定 $h=u^\alpha$，取 $C_1$ 足够大，使 $g_{t-C_1u}(h)=0$。由于 $p(\cdot,h)$ 和 $P$ 都局部绝对连续，几乎每个 $s$ 处两份质量斜率唯一，在质量区间 $[t-C_1u,t]$ 对任意切态读数均有
$$
         \int_{t-C_1u}^{t}(r_\mu-P'_-(s))\,ds
                         =g_t(u^\alpha)\asymp u^q .
$$
故有总长度至少 $c u$ 的质量集合，其上所有这些切态的热增量至少 $c' u^{q-1}$，常数不依赖 $u$。未把这条下界断言在端点 $t$ 上。

若 $\alpha=\beta=q/3$，(2) 给 $g_t(h)\asymp h^3$，故 $a_t(b)\asymp b^{3/2}$。例如无源热压强有有限的二阶上界时，$\alpha=\beta=2/3$ 即可。这只给两个正的比较常数，尚不足以代替[共形计费公式](../match/conformal.md)要求的三次比值极限。
