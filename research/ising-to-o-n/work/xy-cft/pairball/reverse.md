# 真壁外点振幅和真实平面的整荷分档

**研究推导，待复核。** 取[三次底荷的母盒振幅](../pulse/cube.md)及[真实平面下界](../pulse/lower.md)的全部假设。以其固定整数 $n$ 为新单位，最后沿自由超滤令 $n\to\infty$，用 $\lim$ 表全部迭代极限。取 $T=M/a_*$，$t=8T/|B_1|$，$T\to\infty$。对每个固定 $s>0$，写
$$
             d\mu_s=F_sG_s\,dp
$$
为此单位下[中心点的两端分布](wall.md)，半径可全取有理数。$\mu_s(1)\to1$。下文不将 $\mu_s$ 当成普通磁球面律。$G_s$ 与 $F_s$ 是同一张真壁上的两种预测。

## 外振幅只会向外获得一档

给定任意正数列 $b$，允许随原格及上层指标变化，但各半径使用同一份。记
$$
                p_s(b)=\lim_{K\to\infty}\lim
                                 \mu_s\{G_s\ge b/K\}.
$$
对 $0<s<R$ 有
$$
 \boxed{\qquad
    p_s(b)\le p_R(b),\qquad
    p_s(b)(1-p_R(b))\le C (s/R)^\kappa .
         \qquad}                                                   \tag{1}
$$
特别，若有一处 $p_s(b)>0$，则 $p_R(b)\to1$ 当 $R\to\infty$。这里 $\kappa>0$ 为该荷底层以上的谱隙，可以缩小。

确实在同心两壁的真实联合律 $\Pi=\Pi_{s,0;R}$ 下，直接约去一份 $G_R$ 得
$$
            E_\Pi[G_s/G_R]\le (R/s)^3 E_p[F_s G_s].
$$
零分母处按零处理。故 $\Pi\{G_s\ge b/K,\ G_R<b/L\}$ 的极限至多 $(R/s)^3 K/L$。先令 $L\to\infty$，再令 $K\to\infty$，用精确边缘及[乘积测试混合 (1)](mix.md#结论)即是 (1)。比例不够大时用第一式和放大常数。

## 外振幅不超过临界档

在同一份尺度下有
$$
                 \lim_{K\to\infty}\lim\mu_s\{G_s>Kt\}=0
                              \qquad(s>0).                          \tag{2}
$$
考虑 $W_K=F_s\mathbf1_{\{G_s>Kt\}}$。显然 $\lim t E_p W_K\le1/K$。对 $h\ge Bs$ 取向正第三轴移动距离 $h$ 的整面预测 $\eta_h(W_K)$。由[子事件上的同荷性 (4)–(5)](mix.md#在任一子事件上只留同一物理荷)，在极限中它属于 $\mathcal K_{\bar\chi}$，且
$$
                0\le\eta_h(W_K)\le s^3(2h)^{-3}L_h v_{\bar\chi}.
$$
在同一荷内有一根严格正向量 $w$，可用不超过 $t$ 的非负原格面向量作强代表。取[单侧截幅 (1)](../pulse/lower.md#结论)中的任意紧内正体积盒 $A$，$w=W_A$ 即可。真实面平移到当前镜面时，其真空概率不变。由条件平均和代表的上确界得
$$
          0\le\langle\eta_h(W_K),w\rangle
                           \le\lim t E_p W_K\le1/K .
$$
故 $\|\eta_h(W_K)\|\to0$ 当 $K\to\infty$。具体地把上盖截在 $Lw$ 以下，余下部分的二阶范数随 $L\to\infty$ 趋零，在未截去的部分用 $L/K$ 控制平方积分。按[底层系数与余项 (5)](mix.md#在任一子事件上只留同一物理荷)，
$$
     \lim\mu_s\{G_s>Kt\}
        \le (2h/s)^3\|\eta_h(W_K)\|+C(s/h)^\kappa .
$$
先送 $K$，再送 $h$，证得 (2)。这里不曾假定 $G_s$ 在普通真格概率下有二阶尾。

## 用同一张壁上的小事件识别正质量

中心插入在自身两端律下有
$$
          \lim_{K\to\infty}\lim\mu_s
                 \{F_s\notin[t/K,Kt]\}=0 .                         \tag{3}
$$
确实[母盒位移 (4)](../pulse/cube.md#任意严格内点的混合式)给
$\lim E[G_s|F_s-F_s^\delta|]\le C\delta$，$\delta>0$ 固定且充分小。平均的非负性给
$F_s^\delta\le(\lambda/\delta)^3 F_s^\lambda$，$\delta<\lambda<1$。因此任一事件 $A$ 满足
$$
        \lim\mu_s(A)\le C\delta+\delta^{-3}\lim\mu_s^\lambda(A).
$$
对 $A$ 取 $F_s^\lambda\notin[T/2,2T]$，用[近满盒集中 (2)](../pulse/cube.md#结论)，先让 $\lambda\uparrow1$ 再让 $\delta\downarrow0$。在补集上，$\{F_s<t/K\}$ 的 $\mu_s$ 质量至多 $C/K$，由 $\mu_s^\lambda$ 控制。对 $\{F_s>Kt\}$，在此补集上用 $F_s^\delta\le2\delta^{-3}T$ 和上述差，只要 $K$ 足够大便付 $2C\delta$。这证明 (3)。

于是有等价式
$$
 \boxed{\qquad
       p_s(t)>0
          \quad\Longleftrightarrow\quad
       \exists A\in\sigma(S_s),\,
          \lim\mu_s(A)>0,\qquad\limsup t^2 p(A)<\infty .
       \qquad}                                                     \tag{4}
$$
右向取固定大 $K$ 的 $\{F_s\ge t/K,\ G_s\ge t/K\}$。反向用 (3) 先删去 $F_s>Kt$，在 $A$ 的剩余部分，$G_s<t/L$ 只付 $(K/L)t^2p(A)$，取 $L$ 充分大即可。

## 传到真实平面的整荷

在原格整面二阶超积中取 $\mathcal K_{\bar\chi}$ 的任一非负向量 $w$ 和它的非负代表 $w'$。有
$$
      p_s(b)>0\ \text{在某一 }s>0
             \quad\Longrightarrow\quad
       \lim_{\delta\downarrow0}\lim
                   E[(w')^2\mathbf1_{\{w'<\delta b\}}]=0 .         \tag{5}
$$
特别，若 (4) 的小事件存在，配合[上截幅 (8)](../pulse/lower.md#对所有非负测试的截幅)就有
$$
         \lim_{K\to\infty}\lim E[(w')^2
                              \mathbf1_{\{w'\notin[t/K,Kt]\}}]=0 .
                                                                    \tag{6}
$$
于是[条件振幅律 (7)](../fixed/test.md#条件独立的多份试验)满足 $\lambda_x(\{0\})=0$，还不能把它认成 $\delta_1$。

为证 (5)，按假设取常数 $c>0$ 使 $\lim\mu_s\{G_s\ge c b\}>0$。置 $W=F_s\mathbf1_{\{G_s\ge c b\}}$，则 $\lim b E_p W\le 1/c$。由[同一荷的底层系数 (5)](mix.md#在任一子事件上只留同一物理荷)，对充分大的固定 $h/s$，$\eta_h(W)$ 在 $\mathcal K_{\bar\chi}$ 中非零。其原格代表 $w'$ 满足 $\lim b E w'\le 1/c$，故 (5) 左侧所需的小振幅平方积分至多 $\delta/c$。

最后这份**低于整档的平方质量**在每个固定荷上是标量乘范数平方，可直接用[面振幅分档 (1)](../pulse/packet.md#同一荷上的同一份尾)的原格证明。具体地，取整面超积中由 $|u|\le C b$ 张成的闭空间，去掉其中的同档部分，即再要求 $p_\Pi(u\ne0)\le C/b^2$ 所张成的闭子空间。两个投影之差的二次型恰为 (5) 左侧的平方质量，由截幅望远镜。两空间都约化正热步，因真转移在一阶和上确界都是收缩；它们也约化全部有界真格面乘子。固定局部角乘子有有界真格乘子代表在物理空间上强实现，故上述投影差的压缩同[全部角乘子](../armmotion/masa.md#结论)和正热步对易。由[荷判据 (1)](../fixed/cone.md#结论)得所称标量性。于是这一质量在一根非零向量为零就对整荷为零。

没有从 (2)–(3) 得出 $p_s(t)>0$。若 $p_s(t)=0$ 对一切 $s$，则 (4) 表明任意 $O(t^{-2})$ 的壁事件都在中心两端律下消失。此时 (5) 仍可用其它尺度，例如一张固定壁的 $G_s$ 中位数。
