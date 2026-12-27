# 在同一整层读两根不同尺度的磁腿

研究推导，待复核。采用[全格绝对响应](whole.md)的三维最近邻零场模型、$G,g,s,d,X_d,T,H,K$，写 $a_d=X_d/d^3$。先说明一项近处预测估计。这里不假设 $G(v)$ 与 $a_d$ 有相对下界，也不用对数温差商。

## 两份整层预测乘积

考虑[坐标整层或面对角整层](../targetclock/projection.md#格上估计)。分别有两枚磁点，离同一整层的距离分别 $\asymp t,\asymp d$，$1\le t\le d$，可在不同侧。其对该层的单分量条件均值分别记为 $A,B$。允许任意切向移动。有固定 $\eta>0$ 和 $c>0$ 使
$$
 \boxed{\quad
            \langle A^2 B^2\rangle
              \lesssim g(\lfloor c t\rfloor)g(\lfloor c d\rfloor)
                           +(t/d)^\eta a_t a_d .
       \quad}                                                       \tag{1}
$$
可和点以外，若零场偶周期极限空间混合，同一结论也成立。第一项来自两处各自的二次矩。误差给出两份预测在尺度比分离时的绝对解耦。

用到以下移动估计。将读远磁腿的整层向该腿推进 $m\le c_1d$ 步，$c_1$ 充分小，新条件均值记为 $B_m$。把两者都放在同一份自旋上，有
$$
                  \|B_m-B\|_4\lesssim (m/d)^{1/6}\sqrt{a_d}.
                                                                    \tag{2}
$$
事实上整层 Markov 性给 $\mathbb E[B_m\mid\text{原层}]=B$，二范数差的平方为两份反射平方之差。对轴向或面对角正转移，保留固定比例的实间隙，其余谱乘子用 $(1-z^{2m})z^{c d}\lesssim m/d$，得到 $C(m/d)a_d$。对角可按每两层作一步，固定目标磁点的奇偶类，必要时在起点先作一次相邻层的条件期望。八范数由[单腿预测 (1)](../targetclock/projection.md#格上估计)至多 $C\sqrt{a_d}$，插值即得 (2)。若磁点与层相差额外一个半步，可先对完整步层作估计，再用条件 Jensen。

为证明 (1)，$t/d$ 有正下界时直接对两腿用四范数。以下取此比充分小。把近磁点改成该点附近格基小盒内的平均 $Y$，盒边长 $l=\max(1,\lfloor\delta t\rfloor)$，$0<\delta\le c_2$，起点取该磁点，保留至少原来一半的法向距离。记 $A_l$ 为此平均的同层预测，有
$$
     \|A-A_l\|_2\lesssim\delta\sqrt{a_t},\qquad
                \|Y\|_4\lesssim \delta^{-3/2}\sqrt{a_t}.
$$
首式是[格基平均之差](../targetclock/projection.md#格上估计)取一次差。每个法向或切向实步平移 $O(l)$，预留至少固定比例原间隙后，差乘子由谱锥至多 $Cl/t$。若 $l=1$ 直接不动。第二式用同处的实盒平均和 $a_l\lesssim(t/l)^3a_t$。于是将 $\langle A^2 B^2\rangle$ 中的 $A$ 都换成 $A_l$，误差为 $O(\delta a_t a_d)$，对 $A-A_l,A+A_l,B^2$ 分别取 $2,4,4$ 范数即可。

令 $Y^*$ 为 $Y$ 关于原层的镜像。给定整层的两侧独立给
$$
                    \langle A_l^2 B^2\rangle=\langle YY^* B^2\rangle .
$$
取 $m\asymp\sqrt{td}$，向远腿移动至新层。用 (2) 将右边的 $B$ 换成 $B_m$，误差至多 $C\delta^{-3}(m/d)^{1/6}a_t a_d$。现在 $YY^*$ 支在半径 $C t$ 的格盒内，距新层至少 $c m$。由[局部块与整半空间的最大相关](../../../ising-to-o-n/work/continuity/prediction.md#结论)，
$$
         |\operatorname{Cov}(YY^*,B_m^2)|
                      \lesssim\delta^{-3}(t/m)^{1/2} a_t a_d .
$$
对面对角面，局部块关于该面的镜像沿至少一个格轴相隔 $\gtrsim m$，在该轴再作一次中面反射 Cauchy，故同一预测上界成立。两均值乘积中 $\langle YY^*\rangle\lesssim g(\lfloor c t\rfloor)$，$\langle B_m^2\rangle\lesssim g(\lfloor c d\rfloor)$，均为实际分离点对。取 $\delta=c_2(t/d)^{1/48}$，三项误差证明 (1)。

## 只用同温比热的近磁点响应

在可和点，对每一磁点对及每个 $\ell\le C_*d$ 有
$$
 \boxed{\quad
     \sum_{e:r\le\ell}|b_e(x)|
          \lesssim \sqrt{H a_d X_{\ell}}\,,\qquad
                T(x)\lesssim\sqrt{H s\,a_d}\, .
       \quad}                                                       \tag{3}
$$
后一式合用[远部界 (1)](whole.md#结论)。与该文的 $K$ 不同，$H$ 只读同温的压强曲率。付出的是 $a_d$ 代替 $G(x)$，这里只在点态作此替换。

具体地，令 $t$ 为二进档，$r\in[t,2t)$。若 $t\asymp d$，由[整层分组 (3)](../targetclock/holder.md#一张表在同一个空带内)直接得到 $C\sqrt{a_t a_d}\sqrt{H t^3}$。这里任一组至多 $C t^3$ 条键的有号中心和 $V$，系数模至多一，有
$$
                    \|V\|_2\lesssim\sqrt{H t^3}.
$$
确实[可和点的立方体方差](../pressure/remainder.md#结论)与[真键的方向差 (1)](contrast.md#实方向上的估计)给任意键权的方差至多 $C H$ 乘权的平方和。$t$ 有界时远腿单独反射给同一档界。这样的档只有常数个。

余下 $t\ll d$ 的档按同一分组取法向和符号，以近磁腿为左侧。该组所有支撑在法向宽 $O(t)$ 的条带内，到近、远磁点有 $c t,c d$ 的空带。对每组有
$$
 \begin{aligned}
   |\langle (s_0\cdot s_x)V\rangle|
       \lesssim{}&
        t^3 B(t)\sqrt{g(\lfloor ct\rfloor)g(\lfloor cd\rfloor)}
          +(t/d)^{\eta/2}\sqrt{H X_t a_d} .                         \tag{4}
 \end{aligned}
$$
这里 $B(t)$ 为[全格远部 (4)](whole.md#远部保留两份真实谱)中调整固定距离比例后的真键预测界，仍有 $\sum_t t^3 B(t)^2\lesssim H$。说明 (4)。

* 两磁腿同侧时，在近腿与条带间隔中间取整层，$V$ 的预测二范数至多 $C t^3 B(t)$。点对的预测平方用[整层配对](../targetclock/crossing.md#任意齐次场的预备)中的普通磁四点上界，每一配对都至多 $C g(\lfloor ct\rfloor)g(\lfloor cd\rfloor)$，因为远腿到另外三点以及镜像远腿到另外三点都有 $\gtrsim d$ 的距离。得到首项。
* 两磁腿异侧时，左右各取一层，离条带至少 $ct$，两层相距 $O(t)$，从左层看两磁点的距离分别为 $\asymp t,\asymp d$。令 $A,B$ 为两磁分量投到左层的预测，$B_m$ 为远腿投到右层的预测。条件独立后只须估计 $\langle A V B_m\rangle$。先按 (2) 换成 $\langle A V B\rangle$，用 $A$ 的四范数及 $V$ 的二范数，误差至多 $C(t/d)^{1/6}\sqrt{H X_t a_d}$。换完后可将 $V$ 投到左层，预测范数仍至多 $C t^3 B(t)$。对 $AB$ 用 (1)，主项如上。余项再用 $t^{3/2}B(t)\lesssim\sqrt H$，得到 (4)。

每组取实际符号，求和即给该档绝对响应。主项按[磁谱预算 (2)](whole.md#远部保留两份真实谱)及能量预算作 Cauchy，所得至多 $C\sqrt{H X_\ell g(\lfloor cd\rfloor)}$。余项仅用 $X_t\le X_\ell$ 和几何级数即可。由 $g(\lfloor cd\rfloor)\lesssim a_d$ 得 (3)。不需 $X_t$ 对 $X_d$ 有任意严格幂的相对增长。
