# 方差改变以后用任意磁窗作终点

**研究推导，待复核。** [指定格点的终端试验](avoid.md)可以按正权求和，但那样直接支付权的总和。这里允许一枚任意非负终窗，以其初始磁能量范数支付，另乘一份响应比的对数平方根。对一整批事先选的点，可在给定实际前缀后再计算最小费用。

## 结论

有限连通零场铁磁球面，固定整数 $N\ge2$，初始平方半径表 $q>0$，实轴用 $\sqrt2s^1$ 的实际腿，$V_q$ 为二点，$\mu_{w,u}^q$ 为[普通桥](../traceaxis/active.md#普通链的绝对时间)，质量 $V_q(w,u)$。给任意非负窗 $w,f,u$，假定
$$
    P_0=V_q(f,f)\le K,\qquad h=V_q(w,f)>0,\qquad
    d=\sqrt{V_q(u,u)}>0 .
$$
沿桥 $P_t=V_{q_t}(f,f)$，$q_t$ 为扣去此前实际时间的剩余表。记
$$
                a=V_q(w,u),\qquad L=1+\log(1+a/(hd)).
$$
则对 $0<\eta\le1$ 有
$$
      \boxed{\quad
         \mu^q_{w,u}\{\sup_t |P_t-P_0|\ge\eta\}
                                   \le C_{K,\eta} hd\sqrt L .
        \quad}                                                       \tag{1}
$$
上确界含终止时刻。两根端窗都可极弱，不要求 $P_0$ 的正下界或任何高斯条件。

在真实 $w\to f$ 归一桥上，取 $\tau$ 为 $|P_t-P_0|$ 首次达到 $\eta$ 的时刻。若此后 $s$ 由真实前缀选出，尚未读完才算成功，则
$$
  \mathbb E_{wf}^q\left[
      \mathbf1_{\rm 成功}\frac{V_{q_s}(I_s,u)}{V_{q_s}(I_s,f)}
                   \right]\le C_{K,\eta}d\sqrt L .                  \tag{2}
$$
$u$ 在起始时固定，停法可用全部历史。只须在该停法将终窗换回 $u$ 并使用 (1)。同样把终止检测改为时间积分可得
$$
  \mathbb E_{wf}^q\int_{\tau}^{\zeta}
                \frac{u(I_s)}{V_{q_s}(I_s,f)}\,ds
               \le C_{K,\eta} d\sqrt L
$$
其中 $\zeta$ 是寿命，无触及时按零计。事实上在一次停留内部截断，末段权为分母，前段以 $u$ 作终点正好是经历过门槛的 $w\to u$ 桥。

## 极弱端下的指数尾

以 $u/d$ 代 $u$，下文取 $d=1$。记 $Z(sv)$ 为 $sX_v$ 的配分比，星号表被积桥末图，$v\ge0$。由标记路配对和实色正性有
$$
 \begin{split}
      \int Z_*(s u)\,d\mu_{w,f}^q
       &\le \langle X_w X_f e^{sX_u}\rangle_q\\
       &\le \sum_{j\ge0}\frac{s^{2j}}{(2j)!}
                     \langle X_w X_{f+u}^{2j+1}\rangle_q
          \le C_K (h+a)e^{C_K s^2}.
 \end{split}                                                       \tag{3}
$$
最后用[单弱腿各阶上界](../unmarked/extra/weak.md#同窗磁矩)，因为 $V_q(f+u,f+u)$ 有界。对 $s\in\mathbb R$，$Z_*(s u)\ge\frac12\exp(|s|\sqrt{V_*(u,u)})$，由偶幂 Jensen 和双曲余弦。于是以 $s$ 取 $\sqrt l$ 的一个小常数倍，得到
$$
       \mu_{w,f}^q\{V_*(u,u)>l\}\le C_K(h+a)e^{-c_K l}.              \tag{4}
$$
用 $u$ 代替 $f$ 作为真终点，得到末图 $V_*(u,u)$ 的尾至多 $C a e^{-c l}$。利用[全程方差与末图预测](../overlap/reopen.md#停下时的高次幂)，
$$
       V_{q_t}(u,u)\le C\,\mathbb E_{w,u}
                           [V_*(u,u)\mid\mathcal H_t] .
$$
因此对一份较小的指数矩取条件 Jensen 并用极大不等式，
$$
              \mu_{w,u}^q\{\sup_t V_{q_t}(u,u)>l\}
                                             \le C a e^{-c l}.       \tag{5}
$$

取 $M=C_0 L$，$C_0$ 依赖 $K$，充分大。则 (5) 的右侧在 $l=M$ 至多 $C h$。对 $0<t\le c_0/\sqrt M$，有
$$
             K_{wf}(-t u)
          =\int \frac{Z_*(-t u)}{Z(-t u)}\,d\mu_{w,f}^q
                  \lesssim_K h .                                   \tag{6}
$$
确实在 $V_*(u,u)\le M$ 用磁根乘积上界 $Z_*(-t u)\le e^{t^2M/2}$，另一部分按 (4) 对 $e^{t^2 V_*(u,u)/2}$ 积分即可。$c_0$ 可取小的绝对常数。这一步使代价只随 $a/h$ 改变，$w$ 的自身能量不出现。

## 终窗的弱场

设 $0<s\le1$，先保留参数 $t>0$，取
$$
                          A=t u+s f,\qquad D=-t u .
$$
按[两场亲和度 (2)](probe.md#带局部场的亲和度)用 $w$ 作微分端，全部场都在同一轴。写 $R_A=Z_*(A)/Z(A)$。与[根闭迹的 (8)](return.md#任意弱响应时根闭迹上的磁方差)相同，
$$
 \begin{split}
    t\int(\sqrt{R_A}-\sqrt{R_D})^2\,d\mu_{w,u}^q
       &\le s\big(\sqrt{K_{wf}(A)K_{wf}(D)}-K_{wf}(A)\big)\\
       &\le s K_{wf}(D)/4 .
 \end{split}                                                       \tag{7}
$$
固定 $s$ 足够小，只依赖 $K,\eta$，再取 $t=c_{K,\eta}/\sqrt M$，使 (6) 适用。将证明
$$
     \int |P_*-P_0|\mathbf1_{\{|P_*-P_0|\ge\eta/2\}}
                                  \,d\mu^q_{w,u}
                          \lesssim_{K,\eta} h\sqrt M .                \tag{8}
$$

当 $V_*(u,u)>M$，由 (3) 交换 $f,u$（最后仍用 $f+u$），得到 $\int P_*^2\,d\mu^q_{w,u}\lesssim_K h+a$。再用 (5) 及 Cauchy，先前的 $C_0$ 取得充分大时，这部分在 (8) 中至多为 $C_K h$。

留下 $V_*(u,u)\le M$，将 $Z_*(A)$ 写为在 $s f$ 上扰动 $t u$。若 $P_*$ 有上界 $K_1$，则
$$
 \left|\frac{Z_*(A)}{Z_*(D)}-Z_*(s f)\right|
                               \lesssim_{K_1} t\sqrt M .
$$
由 Cauchy 即可，$\langle(e^{tX_u}-1)^2\rangle_*\le e^{2t^2 M}-1$，而 $Z_*(2s f)$ 只付固定常数。初图同理。取 $s$ 小，使 $|P_*-P_0|\ge\eta/2$ 时两份 $s f$ 配分相差至少 $s^2\eta/8$。确实对较大者用二阶项下界，对较小者用 $\exp(s^2\min(P_*,P_0)/2)$ 上界，较小方差至多 $K$。故给定 $K_1$ 后，$c_{K,\eta}$ 取得足够小，就使 $|\sqrt{R_A}-\sqrt{R_D}|$ 在这一部分有固定正底。

可先取 $K_1$ 足够大，只依赖 $K,s$。当 $P_*>K_1$，因 $A$ 非负，
$$
       R_A\ge Z_*(s f)/Z(A)\gtrsim_K s^2 P_*,
                       \qquad R_D\le e^{t^2 M/2}\le2 .
$$
于是此处 $(\sqrt{R_A}-\sqrt{R_D})^2\gtrsim_{K,s}P_*$。合并两种情形用 (6)、(7)，得到 (8)。

## 任意时刻

在 $\mu^q_{w,u}$ 上首次触及 $\eta$ 时停止，只计读完以前成功且 $V_{q_\tau}(u,u)\le M$ 的质量 $m$，另一部分按 (5) 上控。记此处 $j=I_\tau$，二点用当前表。按[停时换端的二次型](revisit.md#在闭迹上停下)，
$$
   |P_\tau-\mathbb E[P_*\mid\mathcal H_\tau]|
       \le B+2\sqrt{(K+1)B},\qquad
                       B=\frac{V(j,f)V(u,f)}{V(j,u)} .
$$
此时 $V(u,f)\le\sqrt{(K+1)M}$，故在成功部分积分 $B$，用另一份真实终端 $f$，至多付 $C_K h\sqrt M$。再用 (8)，得
$$
   \eta m\le (\eta/2)m+C_{K,\eta}
              \left(h\sqrt M+\sqrt{m h\sqrt M}\right).
$$
读完时才触及用 (8)。此即所需 (1)，恢复 $u$ 的单位即可。

## 选点

在任意当前图上取一批位置 $B$，可以令 $u$ 为它们的指示，也可以取任一非负窗使 $V_q(y,u)$ 在 $B$ 有下界。直接取指示时，由 (2) 在首次发现 $I_s\in B,\ c_s=V_{q_s}(I_s,f)/q_s(I_s)<2r$ 时停下，即得
$$
   \Pr^q_{wf}\{\exists s\ge\tau,\ s<\zeta:\ I_s\in B,\ c_s\le r\}
     \le C_{K,\eta}\,r\,\sqrt{V_q(B,B)}
       \sqrt{1+\log\left(1+\frac{\sqrt{V_q(w,w)}}h\right)} .
$$
确实在该点有 $V_{q_s}(I_s,u)\ge q_s(I_s)/\alpha$。更一般地可在 $u\ge\mathbf1_B$ 中应用 (2) 并对其右侧取下确界。只在初图有势下界的其它窗，则还须在停时另证同样的当前下界。与[逐点的版本](avoid.md#有限图)可取两者较小值。这里的初图可以是任一真实停点的当前表，$w$ 为这次活动点，$u,B$ 可由此前资料选择。没有对任意自选的 $B$ 给出仅由点数决定的磁能量改进。
