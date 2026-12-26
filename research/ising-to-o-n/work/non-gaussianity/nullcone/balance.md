# 任意两枚弱端不能消去第三窗的全部方差

**研究推导，待复核。** [任意磁窗在整桥后的上界](orbit.md)可以反向比较一次矩。证明用两次[逐点停报](../onset/clock.md)。先按两个外端对各点的响应找一个共同层。在层内取小窗，使它的各个子窗在二点范数中几乎共线。对该小窗加很大的固定纵场，两个外端仍各自响应每个有固定份额的子窗。由此保住两外端间的横向二点。

## 结论

有限零场铁磁球面，整数 $N\ge3$，允许任意平方半径表，单色用 $\sqrt2s^1$ 且含实际半径。取任意非负窗 $w,f,u$。用 $V$ 表初图二点，$h=V(w,f)>0$，$V_t$ 表按 $h$ 归一的普通 $w\to f$ 桥上当前图的二点，$V_*$ 表末图。有绝对常数 $c,C>0$ 使
$$
     \boxed{\qquad
           c V(u,u)\le\mathbb E_{wf} V_*(u,u)
                                      \le C V(u,u).
           \qquad}                                                    \tag{1}
$$
因此在任意真实前缀停时 $t$，给定此前资料 $\mathcal H_t$ 后有
$$
   c V_t(u,u)\le\mathbb E_{wf}[V_*(u,u)\mid\mathcal H_t]
                                     \le C V_t(u,u).
$$
可在停时选择 $u$，包括微观的点集指示。若 $u$ 预先固定且 $V(u,u)>0$，则
$$
    \boxed{\qquad
       \Pr_{wf}\{\sup_t V_t(u,u)\ge L V(u,u)\}
                       \le C e^{-c L}\quad(L\ge0).
      \qquad}                                                        \tag{2}
$$
的确停下以后按余图的活动点到 $f$ 应用 (1) 即得条件比较。再取[末图指数尾 (2)](orbit.md#有横向平面的有限图)给出的一份小指数矩，条件 Jensen 和鞅极大界给出 (2)，停留内可按时间网加密。没有 Wick 假设、尺度要求或端点响应的下限。

## 剥出两端响应都可比的一层

只证 (1) 下界。反设沿一列有限图，
$$
      V(u,u)=1,\qquad T(u,u)\longrightarrow0,\qquad
                T(b,d)=\mathbb E_{wf}V_*(b,d).
$$
由连续性可取图连通、半径正。记 $u_E=u\mathbf1_E$，在 $u$ 的支撑上写
$$
 d_i=V(i,u),\quad \pi_i=u(i)d_i,\quad
           a_i=V(w,i)/d_i,\qquad b_i=V(f,i)/d_i .
$$
$\pi$ 为概率。按 $a_i,b_i$ 的二进档同时分层。先证明同层的二点总和有绝对正底。

若 $a_i\le L$ 于 $S$，$a_i\ge H$ 于 $E$，用[反平均值界 (1)](../onset/clock.md#逐点停报给出无平方和代价的反平均值界)于外端 $w,u_S$，中间点取 $E$ 上速率 $u(i)/V(w,i)$。分子是 $V(u_S,u_E)^2$，故
$$
 \begin{aligned}
  L\pi(S)\ge V(w,u_S)&\gtrsim
      \frac{V(u_S,u_E)^2}
           {\sum_{i\in E}u(i)V(i,u_S)V(i,u_E)/V(w,i)}\\
          &\ge H V(u_S,u_E),
 \end{aligned}
$$
末步因 $V(i,u_E)\le d_i$。对 $a$ 的每个低档 $S$ 取 $E$ 为高出至少 $m$ 档的全体，再求和，得到跨这些档的二点总量至多 $C 2^{-m}$。对 $b$ 同理。固定足够大的绝对常数 $m$，两坐标档差都小于 $m$ 的部分至少还有一半总量。每层只有有界多邻层，邻层之间用 Cauchy 即得
$$
       \sum_{\text{层 }J}V(u_J,u_J)\gtrsim1 .
$$
$T$ 逐项非负，故可选一层，满足 $T(u_J,u_J)/V(u_J,u_J)\to0$。重把 $u_J$ 按自身标准差规范为 $u$，把 $\pi$ 限在该层再归一。下文只用这份概率，不按新 $u$ 重算 $d_i$。写 $a=V(w,u), b=V(f,u)$，则
$$
  \tfrac12\pi_i a\le u(i)V(w,i)\le2\pi_i a,\qquad
  \tfrac12\pi_i b\le u(i)V(f,i)\le2\pi_i b.
                                                                    \tag{3}
$$
两侧响应比仍只跨有界倍数。由[一层的比较](orbit.md#一层的交叉项)得 $a b\lesssim h$。也可对本层直接用速率 $u(i)/V(f,i)$。

## 找出几乎共线的一枚窗

对任一非负 $v$ 置 $\rho(v)=V(w,v)V(f,v)/h$。由[空轴二次型](revisit.md#在闭迹上停下)，
$$
 |V(v,v)-T(v,v)|\le \rho(v)+2\sqrt{V(v,v)\rho(v)}.
                                                                    \tag{4}
$$
因此 $ab\gtrsim h$，并且同时对每个子集 $E$，
$$
          V(u_E,u_E)\le C_0\pi(E)^2+2 T(u,u).
                                                                    \tag{5}
$$
$C_0$ 是绝对常数。这里用到了 $T$ 在非负窗上的逐项正性。

给定任意小常数 $\delta>0$，可以进一步限制 $u$ 在 $\pi$ 质量至少 $c_\delta>0$ 的一个子集上，再归一两者，使
$$
   \sup_E V(u_E-\pi(E)u,u_E-\pi(E)u)\le\delta .                       \tag{6}
$$
同时 $T(u,u)\to0$、$V(u,u)=1$，且 (3) 及 $ab\asymp h$ 仍取**绝对**常数。为证 (6)，在本节最初的规范中，从整层 $S$ 开始比较
$$
              D(S)=V(u_S,u_S)/\pi(S)^2 .
$$
初值为一。若在 $S$ 内按自身规范的 (6) 不成立，则有 $E\subset S$，$r=\pi(E)/\pi(S)$，满足
$$
       V(u_E-r u_S,u_E-r u_S)>\delta V(u_S,u_S).
$$
若 $D(S)\ge1$ 且 $\pi(S)$ 有固定正底，(5) 与三角不等式使 $r,1-r$ 都有只依赖 $\delta,C_0$ 的正底，沿图列只须走得足够远。又
$$
   rD(E)+(1-r)D(S\setminus E)-D(S)
       =\frac{V(u_E-r u_S,u_E-r u_S)}{r(1-r)\pi(S)^2}
       \ge 4\delta .
$$
下一步取 $D$ 较大的子集。只要走固定步数，块质量仍有固定正底，(5) 保证 $D$ 不超过 $C_0+1$。故在用 $\delta,C_0$ 预定的有限步内必停。按此块重作规范得 (6)。原两端的逐点比值在限制后仍只跨两倍，故 (3) 不损失。$ab\asymp h$ 再用一层的比较和 (4)。各窗可随图而变。

## 加纵场后仍有共同响应

固定 $t\ge1$，在 $X$ 轴加 $t u$，以 $K=K_{tu}$ 表横向二点，留出 $Y,Z$ 两轴。$t$ 稍后取足够大的绝对常数，(6) 中的 $\delta$ 可以依赖 $t$ 任意小。记 $k=K(u,u)$。由[单腿交错的谱表示](../overlap/relative.md#先不追求小量)，
$$
      (1+t^2)^{-1}\le k\le1,\quad
        K(w,u)\ge a/(1+t^2),\qquad K(f,u)\ge b/(1+t^2).
                                                                    \tag{7}
$$
对任意 $i$，用[两弱端的指数矩 (2)](orbit.md#有横向平面的有限图)，
$$
      K(w,i)\le C_t V(w,i),\qquad K(f,i)\le C_t V(f,i).
                                                                    \tag{8}
$$
这里 $C_t$ 可很大，所求的下界不会含有它。

当 $\delta$ 充分小，对任意预给的 $\epsilon>0$ 有
$$
       \sup_{E,F}|K(u_E,u_F)-k\pi(E)\pi(F)|\le\epsilon.
                                                                    \tag{9}
$$
确实令 $v=u_E-\pi(E)u$，零场的横色 $Y_v$ 有二阶矩至多 $\delta$，六阶矩由 $|v|\le u$、实色配对和 $u$ 的根乘积一致控制。由 Cauchy，$\langle Y_v^4\rangle\lesssim\sqrt\delta$，再与 $e^{tX_u}$ 作 Cauchy 得 $K(v,v)=o_\delta(1)$，对固定 $t$ 一致。用横色二点的 Cauchy 得 (9)。

取任意 $\pi(E)\ge1/8$。由 (9) 先对 $F$ 取正差和负差，再将 $E$ 换成全体，得
$$
       \sum_i |u(i)K(i,u_E)-k\pi(E)\pi_i|\le 2\epsilon,
       \qquad \sum_i |u(i)K(i,u)-k\pi_i|\le 2\epsilon.
$$
故有集合 $S_E$，其补的 $\pi$ 质量至多 $C\epsilon/k$，在其上
$$
       u(i)K(i,u_E)\ge k\pi(E)\pi_i/2,\qquad
                        u(i)K(i,u)\le2k\pi_i .
$$
由 (3)、(7)、(8)，选 $\epsilon$ 充分小，统一有
$K(w,u_{S_E})\ge K(w,u)/2$，且 $f$ 端同理。在带场图上用[保留两根空轴的停报](orbit.md#一层的交叉项)，外端 $w,u_E$，速率 $u(i)/K(i,u_E)$ 于 $S_E$。得到
$$
  K(w,u_E)\gtrsim
     \frac{K(w,u_{S_E})^2}
          {\sum_{i\in S_E} u(i)K(w,i)K(i,u_{S_E})/K(i,u_E)}
               \gtrsim \pi(E) K(w,u).
$$
同样 $K(f,u_E)\gtrsim\pi(E)K(f,u)$。两个隐常数都与 $t$ 无关。

于是存在一份 $\pi$ 质量至少 $1/2$ 的集合 $H$，在其上同时有
$$
    u(i)K(w,i)\gtrsim \pi_i K(w,u),\qquad
    u(i)K(f,i)\gtrsim \pi_i K(f,u),\qquad u(i)K(i,u)\le2k\pi_i .
$$
确实前两项各用违反相应小常数下界的点集作 $E$，其质量必小于 $1/8$，最后一项用 (9)。最后一次停报以 $w,f$ 作外端，速率取 $u(i)/K(f,i)$ 于 $H$。同样计算得
$$
       K(w,f)\gtrsim K(w,u_H) K(f,u)/k
                 \gtrsim a b/(1+t^2)^2
                 \gtrsim h/(1+t^2)^2 .                             \tag{10}
$$

## 与末图假设矛盾

对上面选出的 $u$，仍有 $T(u,u)\to0$。由 Markov 得 $V_*(u,u)\to0$ 依概率，故余图的配分比 $P_*(t)=\langle e^{t X_u}\rangle_*$ 趋一，使用 $1\le P_*(t)\le e^{t^2 V_*(u,u)/2}$ 即可。按 (1) 的已知上界所引的[指数矩](orbit.md#有横向平面的有限图)，$\mathbb E_{wf}P_*(t)^2\le\mathbb E_{wf}P_*(2t)\le e^{C t^2}$。因此
$$
     K(w,f)/h=\mathbb E_{wf}P_*(t)/\langle e^{t X_u}\rangle
                        \le (1+o(1))/\cosh t,
$$
末步用零场偶矩 Jensen 及 $V(u,u)=1$。先把 $t$ 取到与 (10) 的绝对常数相矛盾，再选 $\epsilon,\delta$ 和充分远的图，矛盾。于是 (1) 成立。

该下界在零场初图上使用。证明中加场是比较手段，尚未将任意旧场加入 (1) 的假设。不同的第三、第四窗之间只由 Cauchy 得两份自身能量范数的乘积，此处未得每种指定配对逐边的下界。
