# 一条近桥仍留在表中的三角配对

**研究推导，待复核。** 任意有限零场铁磁单位球面图，固定有限 $N\ge3$。写 $\phi=\sqrt2\,s,\ z=s^1+\mathrm i s^2,\ Y=\phi^3$。用
$$
   V(f,g)=\langle z_f\bar z_g\rangle,\qquad
   S(p,q;f,g)=\tfrac12\big(V(p,f)V(q,g)+V(p,g)V(q,f)
                                -\langle z_p z_q\bar z_f\bar z_g\rangle\big),
    \qquad S_p(f,g)=S(p,p;f,g).
$$
$\Pi(p,f;q,g;\ldots)$ 表[指定普通桥](../traceaxis/active.md#普通链的绝对时间)在原图上的总质量，使用实际时间的规范，单桥为 $V$。每枚端窗都按自己的位置线性延拓到实窗。

## 结论

取非负窗 $P,q,U,W$，实窗 $D=W-U$，置 $H=U+W$。允许 $V(P,P), V(H,H)$ 很大。假设
$$
          V(P,q)+V(P,H)+V(q,q)+V(q,H)\le C_0,
$$
以及对某个 $\gamma>0$ 有
$$
       V(P,D)^2+V(q,D)^2+S_q(q,q)+S_q(H,H)
                             +S(P,q;H,H)\le \gamma .               \tag{1}
$$
记 $X=S_P(D,D)$。则
$$
   \boxed{\quad
      \Pi(P,D;\, P,q;\,q,D)\ge -C\big(\gamma+\sqrt{\gamma X}\big).
          \quad}                                                    \tag{2}
$$
特别地，对任意固定 $\epsilon>0$ 右端可改为 $-\epsilon X-C_\epsilon\gamma$。这里两次出现同一个近窗 $q$，其中一枚和 $P$ 直接接合。未要求 $P$ 是体积窗。没有限制 $P\to q$ 实际路径的走向。

例如在[两级通量的几何](../arrival/amplify.md#结论)中，用该页的 $P,Q$ 分别乘 $\sqrt r$ 作为这里的 $P,q$，用该页的 $U,W,D$ 分别除以 $\sqrt r$。各式 (1) 的左端至多为该页 $\gamma$ 的常数倍。确实 $V(P,D),V(q,D)$ 用[单腿通量](../reconnect/flux.md#证明)，四个体积腿用[体积磁窗](../summable/window.md)。$S_q(H,H), S(P,q;H,H)$ 用[真根的平移平均 (6) 及证明](../arrival/amplify.md#一枚真根的平移平均)，分别先估 $U,W$ 再对末两腿用半范数三角。下文由有限图推出的矩估计都可固定各窗后取热力学极限。几何缩放后 (2) 左侧等于原窗规范的三桥质量乘 $r$。

## 正交轴上的磁场不会在二阶多出大量正值

在实场 $tY_q$ 下用 $\langle\cdot\rangle_t$，令
$$
       K(t)=\langle z_P\bar z_D\rangle_t,\qquad
       F(t)=\langle z_P^2\bar z_D^2\rangle_t,\qquad
       a=[t^2]F(t).
$$
有
$$
       \boxed{\qquad a\le C\big(\gamma+\sqrt{\gamma X}\big).\qquad}  \tag{3}
$$
先核对两个一致展开。$\gamma$ 充分小、$|t|\le c\gamma^{-1/4}$ 时，
$$
 \begin{aligned}
        K(t)&=K(0)+O(\sqrt\gamma\,t^2),\\
        F(t)&=F(0)+a t^2+O(\gamma t^4).
 \end{aligned}                                                       \tag{4}
$$
关键是高阶误差可以不付两份 $P$ 或两份 $W$ 的自配。

为证 (4)，先取 $V_*=u U+w W$，$u,w\in[0,1]$。再取 $b\in[0,1],\,\xi\in[-1,1]$，写
$$
       Z=\sqrt\gamma\,b z_P+\bar z_{V_*}
                                  +\phi_q^1+\mathrm i\xi Y_q .
$$
这是[实锥内的读数](../summable/average.md#六阶)。有
$$
               0\le-\operatorname{cum}_4(Z)\le C\gamma .            \tag{5}
$$
说明上界。四阶累积量按三种普通配对展开，各个系数由颜色的内积和[四腿二次型](../summable/average.md#两对变量的正性)给出。两枚 $P$ 不能自接，两枚 $V_*$ 也不能自接。于是至多两枚各自出现。下列比较都按 $S$ 在固定非负一对时对另一对半正定，以及逐项非负理解。

* 两枚 $P$ 的项乘 $\gamma$，剩下的系数由 $V(P,q),V(P,V_*)$ 上控。
* 没有 $P$ 时，两枚 $V_*$ 项只用 $S_q(V_*,V_*)$，一枚只用 $S_q(q,V_*)$，其余用 $S_q(q,q)$。都为 $O(\gamma)$。
* 一枚 $P$ 和两枚 $V_*$ 时，系数由 $S(P,q;V_*,V_*)\le\gamma$ 控制。一枚 $P$ 和零或一枚 $V_*$ 时只需
  $$
        S_q(P,q),\qquad S_q(P,V_*),\qquad S(P,q;V_*,q).
  $$
  前两项用 $S_q(P,P)\le C_0^2$ 和 (1) 得 $O(\sqrt\gamma)$，后一项用 $S(P,q;V_*,V_*)\le\gamma$ 及 $S(P,q;q,q)\lesssim1$ 得同一上界。再乘 $\sqrt\gamma$ 即可。

按[锥方向的乘积](../summable/average.md#六阶)，对 $l\ge2$，
$$
         \frac{|\operatorname{cum}_{2l}(Z)|}{(2l)!}
                            \le (C\gamma)^{l/2}.
$$
取 $b^j$ 和 $\xi^{2m}$ 的系数，另在 $u,w$ 上取总次数 $j$，其中 $j=1,2$ 且 $l=m+j$。这一步可以用各变量的 Chebyshev 展开，固定四个区间上总次数至多 $2l$ 的多项式任一系数至多为其上确界的 $C^l$ 倍。例如一元时展开系数至多二倍上确界，而 Chebyshev 多项式的幂次系数绝对和由三项递推至多指数增长，仿射换到 $[0,1]$ 代价仍至多指数。依次对四个变量应用即可。将 $u,w$ 的齐次项组合为 $D$，除去 $\gamma^{j/2}$，得到
$$
   \frac{\big|\operatorname{cum}(z_P^{[j]},\bar z_D^{[j]},
                                                Y_q^{[2m]})\big|}
             {(2m)!}
                         \le C^{m+1}\gamma^{m/2}\qquad(m\ge1).       \tag{6}
$$
方括号指重复传入联合累积量。这里 $\xi$ 的次数保证所取的 $2m$ 枚 $q$ 全为第三轴。对 $j=1$，(6) 是 $K$ 的非常数项；对 $j=2$，是 $F-2K^2$ 的非常数项，因为在第三轴实场下平面转动仍在。奇次场系数全为零。先在零处展开，再在实区间用解析唯一性，半径 $c\gamma^{-1/4}$ 内按几何级数求和就得 (4)。$K^2$ 中二次项以后的部分也只有 $O(\gamma t^4)$，因为 $|K(0)|\le\sqrt\gamma$。

实 $t$ 时[带实横场的稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)保留。因此固定正源 $P$ 的 Hessian 符号仍适用，给出
$$
            F(t)\le 2 K(t)^2,\qquad F(0)=2K(0)^2-2X .
$$
代入 (4)，有 $a t^2\le 2 X+C\gamma(t^2+t^4)$。因 $X\lesssim C_0^2$，可取
$t^2=c_1\max(1,\sqrt{X/\gamma})$
且保持在上述区间，得到 (3)。当 $\gamma$ 不小时，全部所需低阶系数直接由[普通逐对抽取](../reconnect/exchange.md#结论)上控。具体对两枚 $Y_q$ 用第三色使其相互接合，其余同号腿不能自接，故只付所列有界二点。

## 两枚近窗留在同一平面

有
$$
 \left|\langle z_P^2 z_q\bar z_D^2\bar z_q\rangle
            -V(q,q)F(0)\right|
                    \lesssim \gamma+\sqrt{\gamma X}.                 \tag{7}
$$
六阶累积量是[第三阶型的正源变化](../reconnect/mixed.md#一次正源变化不需要平滑根自身的平方) $\partial_q T_P(D,D,q)$ 的固定倍数，因为正负源各三次且对正源保留两枚 $P$。用[混合变化 (4)](../reconnect/hessian.md#混合导数的较小费用)，其模至多
$$
       C\sqrt{S(P,q;D,D)}
                  \big(\sqrt X+\sqrt{S(P,q;D,D)}\big).
$$
所引式中末腿只需是非负窗且与 $P,q$ 的二点有界，故可取 $q$ 本身。又 $S(P,q;D,D)\lesssim\gamma$，由 $U,W$ 分别用 (1) 再用半范数三角。

余下分拆中，$q$ 的两腿互接时恰被 (7) 的第二项消掉。三组二点的其它接法必有两次 $D$ 的一次响应，付 $O(\gamma)$。一组二点乘四阶累积量的三种可能如下。

* $P$ 接 $q$ 时，余项为 $S(P,q;D,D)$ 的固定倍数。
* $q$ 接 $D$ 时，余项用 $|S_P(D,q)|\lesssim\sqrt X$。
* $P$ 接 $D$ 时，余项用 $|S(P,q;D,q)|\lesssim\sqrt\gamma$。

每次有 $D$ 的二点再付 $\sqrt\gamma$，得到 (7)。

最后按指定桥分解。第三轴的两枚近窗只能互接，所以
$$
       2a=\langle z_P^2\bar z_D^2Y_q^2\rangle-V(q,q)F(0).
$$
将 $Y_q^2$ 换为 $z_q\bar z_q$ 后，二者互接的项保持不变，其余四种双射全部给 (2) 左侧。故 (7) 左侧取模以前恰为
$$
                  2a+4\Pi(P,D;\,P,q;\,q,D) .
$$
由 (3) 的上界即证 (2)。这是有号积分的一侧，尚未把不出盒或接触筛选加到指定桥上。
