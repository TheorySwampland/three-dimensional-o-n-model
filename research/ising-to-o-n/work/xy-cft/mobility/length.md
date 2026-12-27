# 用根矩阵和速度本身控制整段长度

**实变量引理，研究推导待复核。** 沿用[二维平方积分引理](annulus.md#陈述)的二维实空间、对称三点张量 $B$、$H,p,R,\gamma,\theta,\epsilon$ 和微分上界。假定 $B(x)x$ 只有零点 $x=0$。时间长度可任意大。则
$$
  \boxed{\quad
   \int_0^L |v(t)|\,dt\ \le\
       C\big(\sqrt{|v(0)|}+\sqrt{|v(L)|}
                      +\|S(0)\|+\|S(L)\|+H^{-1}\big).
        \quad}                                                       \tag{1}
$$
还有一侧不必给出矩阵的加强
$$
  \boxed{\quad
     \int_0^L |v|\,dt \le C
      \big(\sqrt{|v(0)|}+\sqrt{|v(L)|}
             +\min(\|S(0)\|,\|S(L)\|)+H^{-1}\big).
        \quad}                                                       \tag{2}
$$
常数可只依赖张量、$\theta$ 及微分上界中的固定常数，要求 $\sup R$ 和 $\epsilon$ 充分小。

## 随速度和矩阵一起构造三次函数

线性映射 $u\mapsto B(u)$ 有左逆 $J$。在实际变量上定义
$$
      x=-J S,\qquad Z=S+B(x),\qquad
      b=v+Zx-\tfrac12 B(x)x .
$$
于是 $|x|+\|Z\|\le C R$，$|b|\le C R^2$。若 (2) 的微分式没有误差，即[上页 (2)](annulus.md#陈述)中两式左边都为零，则 $x'=v$ 且 $Z,b$ 不动。因此取
$$
      P=b\cdot x-\tfrac12\langle Zx,x\rangle+\tfrac16 B(x,x,x).
$$
这里 $Z,b$ 都按当刻实际值取，并非从一个固定场延拓而来。固定两者时 $\nabla_x P=v$。在有误差时，$\delta=\epsilon+(\sup R)^{2\theta-1}\to0$，有
$$
 \begin{aligned}
       |x'-v|+\|Z'\|&\le C\delta\gamma,\\
       |b'|&\le C\delta R\gamma,\\
       |P|&\le C R^3,\qquad |P'-|v|^2|\le C\delta R^2\gamma.
 \end{aligned}                                                       \tag{3}
$$
确实 $b'=v'+Sx'+Z'x$，又 $(|v|+p^{-8})^{1+\theta}\le R^{2\theta}\gamma$。这个计算解释了为何速度误差须好于 $R\gamma$，也解释了[原格反演](transpose.md#结论)中所需的指数。

## 分段加总

令 $F=\operatorname{sgn}(P)|P|^{1/3}$。从左端依次切出 $\int_a^b\gamma=\eta R(a)$ 的段，若余量不够就停止。每一固定的有限区间内，$p^{-1}$ 有正下界，故切分有限。按[平方积分下界 (3)](annulus.md#陈述)，对每个完整段，记 $h=R(a)$，有两个可能。

* 若 $\int_a^b |v|^2\ge c h^3$，由 (3) 及 $R\le 5h/4$ 知 $P(b)-P(a)\ge c h^3/2$。两端 $|F|\le C h$，故取立方的差商给 $F(b)-F(a)\ge c' h$。
* 若该下界不成立，$\int_a^b p^{-2}\ge c h$，且 $|F(b)-F(a)|\le C h$。

因此每段有共同常数 $C_1,C_2>0$ 使
$$
        \int_a^b \gamma\le C_1(F(b)-F(a))+C_2\int_a^b p^{-2}.
$$
先固定第一种情形所需的 $C_1$，再在第二种情形选 $C_2$，即可保留有号端差。末段若不足一份，$R$ 仍和其左端值可比，故该段的 $\int\gamma$ 及两端 $|F|$ 都由 $C R(L)$ 上盖。望远镜相加，用 $\int_0^L p^{-2}\le2/H$ 得 (1)。未对实立方根在零点求导。

## 从较小的根出发

若 (2) 不成立，取一列使右边括号为 $o(l)$，其中 $l=\int |v|>0$。可按不等式的统一量词令 $\epsilon+\sup R\to0$。由 (1)，$l\to0$。用 $a$ 记矩阵较小的那一端，$b_0$ 记另一端。由 $|R'|\le C\gamma$，有 $\sup R=O(l)$。置
$$
               y(t)=\int_a^t v(u)\,du ,
$$
允许从右向左。用 $\int\gamma=l+o(l)$ 积分两份方程，先得 $S(t)=-B(y(t))+o(l)$，再得
$$
             v(t)=\tfrac12 B(y(t))y(t)+o(l^2)
$$
对全段一致。第二式中 $v$ 方程的误差积分至多 $C l^{1+2\theta}=o(l^2)$，改动 $S$ 的费用至多 $o(l)\int|v|$。在 $b_0$ 处，$|v|=o(l^2)$，而 $\min_{|u|=1}|B(u)u|>0$。故 $y(b_0)=o(l)$，$S(b_0)=o(l)$。这与 (1) 矛盾。

本证明不要求 $v$ 沿一条射线，也不要求一个固定磁坐标在每处都能检测速度。连接各段的是矩阵与速度决定的单一实函数。
