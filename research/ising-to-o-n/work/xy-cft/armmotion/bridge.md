# 在偏移镜面上换成一份半侧测试

**条件原格推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，不要求 W。用[单边无界镜面的半侧比较](../pulserow/detour.md)及[局部制备 (2)–(5)](../twoleg/outside.md#中面以外和中面外部)。后者给出共同的条件乘积分解，不能直接在原真空测度下撤去整张远面。

## 两张镜面之间

设 $P$ 为原格全空间自由态，$I$ 是关于 $x=0$ 对称的一批删弱，$E$ 是两侧任意联合真角测试，$0\le E\le1$。$I,E$ 都支在 $|x|\le a-c$ 内，另一批删弱 $D$ 在 $x\ge a+c$。三份支撑在固定有界区，$c>0$ 固定。记 $q=b_I P$，$b_I,b_D$ 均以 $P$ 的均值一归一化。在 $\Pi=\{x=a\}$ 上按 $P$ 作条件投影，
$$
       g=E_P[b_I\mid\Pi],\qquad k=E_P[b_I E\mid\Pi],\qquad
       h=E_P[b_D\mid\Pi].
$$
通常取整到最近的格点面，余量稍减即可。于是 $0\le k\le g$，三者在 $P$ 下的二阶范数一致有界，且
$$
          q(E)=\int k,\qquad
             q(E b_D)=\int k h,\qquad
                        1\le q(b_D)=\int g h\le C.                 \tag{1}
$$
积分用 $P$ 的面角律。记 $V_L$ 为 $\Pi$ 上半径 $L$ 的固定方片。对只读 $V_L$ 的任意 $0\le F\le1$，固定 $L$ 时有
$$
                \int g F\to0\quad\Longrightarrow\quad
                  \int g h F\to0.                                \tag{2}
$$
这正是上引半侧比较，因 $V_L$ 全在 $0\le x\le a$ 内。该步允许前件中的 $F$ 由盒内外条件核计算，只要读数确实是 $V_L$ 的函数。

## 一阶比值

设 $q(E)\to0$。记 $m_L$ 为 $P$ 下给 $V_L$ 的条件均值。以 $F=m_L k/m_L g$，分母为零处取零。$0\le F\le1$ 且 $\int g F=\int k$。由 (2) 及消去 $V_L$ 项，
$$
 \begin{aligned}
       \int k h
         &= o_{n;L}(1)+\int(k-g F)(h-m_L h),\\
       \left|\int(k-g F)(h-m_L h)\right|
         &\le \int g |h-m_L h| .
 \end{aligned}                                                    \tag{3}
$$
$n$ 为逆格距。故充分条件之一是
$$
  \boxed{\qquad
          \liminf_{L\to\infty}\limsup_{n\to\infty}
                            \int g |h-m_L h|=0 .
          \qquad}                                                 \tag{4}
$$
只需对所用的 $g,h$ 成立。更强的条件是 $\|h-m_L h\|_2$ 同样趋零。再弱一些，在 (3) 第二因子中 $m_L h$ 也可换成任意 $V_L$ 可测的可积逼近，只要乘上 $g$ 后仍可积。

## 二阶比值

写 $u_L(v)=\sqrt{m_L(v^2)}$。对 $v,w$ 取自 $\{1,g,k,h\}$，有统一界
$$
   0\le \int u_L(v)u_L(w)-\int v w\le C L^{-\delta}.              \tag{5}
$$
允许两项积分都乘同一份 $V_L$ 可测的 $[0,1]$ 值权。事实上左端非负由条件 Cauchy。对右端，将平面分成半径 $\sqrt L$ 内片、至 $L$ 的方环和外部。用[同一条件核 (5)](../twoleg/outside.md#中面以外和中面外部)，每一份 $v^2 P$ 在这三段上的边缘，都可以换成自身的前两段边缘乘同一份由方环控制的外部真空核，变差至多 $C L^{-2\delta}$，取充分小 $\delta>0$。$g,k$ 所用镜面反射方向与 $h$ 相反，支撑均与镜面有正距离。固定物理直径的常数可以吸收在 $C$ 中。

为任意两份这样的测度选共同支配测度。平方根密度在二阶中各只动 $C L^{-\delta}$，因 $\left|\sqrt p-\sqrt q\right|^2\le|p-q|$。原来两平方根的内积是 $\int vw$，替换后是 $\int u_L(v)u_L(w)$，加权时仍同理。这给出 (5)。

令
$$
                   F^*=u_L(k)/u_L(g)
$$
分母为零处取零。由 (5)，
$$
 \boxed{\begin{aligned}
    \|k-g F^*\|_2^2&\le C L^{-\delta},\\
            0\le\int g F^*&\le q(E)+C L^{-\delta},\\
             \int k h&\le\int g F^* h+C L^{-\delta}.
 \end{aligned}}                                                    \tag{6}
$$
首行把平方展开，交叉项在 (5) 中取权 $F^*$，主项恰好抵消。第二行先用 $\int g F^*\le\int u_L(k)$，再用 (5) 的 $w=1$。末行对两份内积各用 (5)。

因此还有另一项充分条件。若对任意所用的 $g,h$ 和某一趋于无穷的 $L$ 列，有
$$
   \lim_{L\to\infty}\limsup_{n\to\infty}
       \sup_{\substack{0\le F\le1,\ F\text{ 只读 }V_L\\
                              \int g F\le L^{-\delta/2}}}
                          \int g F h=0,                            \tag{7}
$$
则 $q(E)\to0$ 仍推出 $q(E b_D)\to0$。甚至只需在 (6) 的 $F^*$ 上检查。固定 $L$ 时 (2) 要求前件随格距趋零，而 (6) 第二行的额外项对固定 $L$ 不消失。

## 没有消去的权

记 $\lambda$ 为 $P$ 的面边缘，$\nu=h^2\lambda$。若 $h$ 要在原空间中由 $V_L$ 的乘子作二阶逼近，所需费用恰是
$$
 \begin{aligned}
  \|h-u_L(h)\|_2^2
     &=2\int \left(1-
              \operatorname{Aff}\big(\lambda(dX\mid V_L),
                                \nu(dX\mid V_L)\big)\right)
                                                 \,d\nu_{V_L},\\
  \|h-m_L h\|_2^2
     &\le\|h-u_L(h)\|_2^2\le2\|h-m_L h\|_2^2 .
 \end{aligned}                                                     \tag{8}
$$
$X$ 是方片外部，$\operatorname{Aff}$ 为平方根亲和度。第一式是逐条件内积，第二式还用 $0\le m_L h\le u_L(h)$。上引两份乘积化控制 $\lambda(dX\mid V_L)$ 到方环核的差是按 $\lambda_{V_L}$ 平均，(8) 却要按 $\nu_{V_L}$ 平均。仅由 (5) 不能交换这两个权，本页没有得到 (4) 或 (7) 的无条件版本。

在[把偏缝推到单角](../mask/quadrant.md)的几何，若对推过去的各列能给任一充分条件，即可用 (1) 给出该处的两侧读数传递，再经所引解析回传和[两副本](../mask/twin.md)使用[双切传播](annulus.md)。
