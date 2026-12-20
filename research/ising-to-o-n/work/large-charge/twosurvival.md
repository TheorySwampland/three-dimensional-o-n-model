# 同一副本带双荷时两条重配开迹的回避概率

三维最近邻临界 XY，$\beta=\beta_\chi$，零场自由态。记点名为单位电荷，$C(P)=\langle e^{\mathrm i(P,\theta)}\rangle$，$G_{ab}=C(a-b)$，$K_{ab}=C(2a-2b)$，$|x|=|x|_\infty$。假定
$$
                  G_{0x}\le C_0 g(x),\qquad g(x)=(1+|x|)^{-3/2}.
$$
由[折叠与反射下界](foldpotential.md)的 (2)，$G_{0x}\asymp g(x)$，$K_{0x}\asymp g(x)^2$。取两个物理副本，将两份箭头按原方向叠加，称为 $\alpha$。在各点对 $\alpha$ 入出端（包括外腿）独立均匀配对。真空副本的全部箭头也参与重配。

令 $a=0$，$b=2n e_1$，$U=a-b$。对物理源 $(jU,0)$，$j=1,2$，用相应的有源配分归一为概率 $\mathbb P_j$。写 $D_j$ 为从 $a$ 出发的 $j$ 条重配开迹访问点的并。对整数 $k\ge1$ 令
$$
 d_k=64(k+1),\qquad r_i=d_k^i\ (1\le i\le k),\qquad
 W_k(D)=\frac1k\sum_{i=1}^k r_i^{-3/2}
       \left|D\cap\{w:r_i/4\le |w|\le4r_i\}\right|.
$$
则存在 $\epsilon>0$，使得
$$
 \boxed{\quad\lim_{k\to\infty}\limsup_{n\to\infty}
           \mathbb P_j\{W_k(D_j)<\epsilon\}=0\quad(j=1,2).\quad}    \tag{1}
$$
先固定 $k,n$ 取自由盒穷竭的上极限。常数只依赖以上二点比较与固定模型。

## 有限图的回避比较

任取有限非负耦合图。给集合 $W$ 披露所有碰 $W$ 的 $\alpha$ 闭迹，要求所有带源开迹避开 $W$。设 $a,b\notin W$。按[真空删环](../ising-i/trace.md)所得共同披露测度、点因子和余图记为 $\rho,p,J^p$，写
$$
 F_j=Z_{J^p}(q+jU),\qquad P=p_a p_b .
$$
这里 $2q$ 为披露在另一方向造成的整数荷，$Z_{J^p}$ 是未归一的有源积分。合流的另一方向是第一份减去第二份。故两份余荷为 $q+jU,-q$。剩余每个外端均带一个点因子，求和所有末端指派后，
$$
 C(jU)\,\mathbb P_j(D_j\cap W=\varnothing)=\int P^j F_j F_0\,d\rho,
 \qquad \int F_j^2\,d\rho=C(jU)^2 .                                \tag{2}
$$
第二式只将荷放在未配对方向，此时被配对方向无源。

逐个披露有 $F_2F_0\le F_1^2$。用[两套定向数](../switch/identity.md)固定总无向重图，和方向相同，差方向从 $2U$ 改成零只会增加定向数。可在 $a,b$ 之外配对，将连接两点的段按偏一档及中央二项式计数。允许某个 $F_j$ 为零。于是
$$
 P^2 F_2 F_0\le (P F_1 F_0)^{2/3}(F_2^2)^{1/3}.
$$
由 Hölder，
$$
 \boxed{\quad \mathbb P_2(D_2\cap W=\varnothing)
 \le (G_{ab}^2/K_{ab})^{1/3}
        \mathbb P_1(D_1\cap W=\varnothing)^{2/3}.\quad}              \tag{3}
$$
若标记包含端点，左端为零。独立随机标记也可先平均再用右侧的凹性。特别地，取各点独立以 $1-e^{-h_w}$ 被标记，两侧回避概率可换成 $\mathbb E_j\exp(-\sum_{w\in D_j} h_w)$。两个各带一荷的副本另需一次换向。

## 先固定壳，再送远端至无穷

给出[壳上访问](../sector/annulus.md)的简化应用。固定 $k$，由大到小使用上述半径。对半径 $r$，独立均匀选整数 $u\in[r/4,r/2]$ 和 $v\in[3r,4r]$，在 $u\le|w|\le v$ 上独立投放均值 $t r^{-3/2}$ 的 Poisson 标记。各壳独立，取 $0<t\le1$。令 $W$ 为旧壳标记点的并，$s$ 是 $\mathbb P_1(D_1\cap W=\varnothing)$ 关于旧标记的平均。

写 $\mu_{ab}=G_{ab}\mathbb P_1$，$S_W(a,b)=\mu_{ab}(D_1\cap W=\varnothing)$。若 $r\le|x|\le2r$，则
$$
 \mathbb E_W S_W(x,b)\ \ge\ G_{ab}\big(s-C/d_k-o_n(1)\big).         \tag{4}
$$
把 $x$ 平移回原点，远端变为 $b-x$。对每个固定的平移后标记集，以镜面 $x_1=n$，由[壳上访问 (4)](../sector/annulus.md)可在要求所有碰标记的闭迹留在原点一侧时，以 $o_n(G_{ab})$ 代价将远端换回 $b$。事实上该式根号内是两近邻平移的反射向量距离平方，相对 $G_{ab}$ 趋零。记 $G(w)=G_{0w}$，对平行于镜面的固定 $h$ 用
$$
 0\le G(2ne_1)-G(2ne_1+h)
 \le G(2ne_1)-G((2n+|h|_1)e_1)
$$
和轴向凸性，轴向位移也由凸性控制。附加的闭迹条件可去掉。对每个固定标记点，一条闭迹离开半径 $n/2$ 的盒子，按[壳上访问 (16)](../sector/annulus.md)对所达球面点求和，质量至多 $C n^2 n^{-9/2}=o(G_{ab})$。这对两个远端都成立。固定有限端点的源迹逃出任意大盒的质量由单访求和趋零，碰固定标记的闭迹也可用 (16) 和球面求和截断。因此上述无限体积比较可用反射对称盒先做，再取极限。每个固定 $k$ 的所有可能标记点合起来仍有限。

在平移后把旧环带扩大到 $[u-|x|,v+|x|]$，可耦合增加标记，给回避概率下界。每个旧半径 $R$ 的两端分布总变差损失至多 $C |x|/R$，相加至多 $C/d_k$。这证明 (4)。

在 $\mu_{ab}$ 上取[标号局部时间](../sector/annulus.md)的两倍份额 $T_x$，有 $0\le T_x\le 2\mathbf1_{x\in D_1}$。由该文 (3)，
$$
 \int T_x\mathbf1_{\{D_1\cap W=\varnothing\}}\,d\mu_{ab}
 \ge G_{ax} S_W(x,b)
 -G_{xb}\sqrt{2G_{ax}\sum_{w\in W}G_{aw}G_{wx}} .
$$
旧标记和的期望至多 $C\sum_{R>r}tR^{-3/2}\le C r^{-3/2}d_k^{-3/2}$，只对所选旧半径求和。令 $N=r^{-3/2}|D_1\cap\{x:r\le |x|\le2r\}|$，按 $x$ 求和、除以 $G_{ab}$，由 (4) 得
$$
 \mathbb E_{W,1} [N\mathbf1_{\{D_1\cap W=\varnothing\}}]
 \ge c s-C d_k^{-3/4}-o_n(1),\qquad \mathbb E_1 N^2\le C .
$$
末式直接用[双访](../ising-i/trace.md)及 $\sum_{|x|\le4r}g(x)\le C r^{3/2}$。新环包含所计各点。由 $1-e^{-tN}\ge tN-t^2N^2/2$，新生存率至多
$$
 (1-ct)s+Ct(d_k^{-3/4}+t)+o_n(1).
$$
取任意固定 $L>0$，$k\ge L$，$t=L/k$。确定大环带包含所投随机环带，迭代得
$$
 \limsup_{k\to\infty}\limsup_{n\to\infty}\mathbb E_1 e^{-L W_k(D_1)}
 \le e^{-cL}.
$$
由 (3) 及 $K_{ab}\asymp G_{ab}^2$，双荷的相应上界为 $C e^{-2cL/3}$。最后选 $0<\epsilon<c/2$，再送 $L\to\infty$ 即得 (1)。
