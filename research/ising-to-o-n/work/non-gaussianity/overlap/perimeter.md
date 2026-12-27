# 在参考桥少去的区域把杀死加到无穷

**研究推导，待复核。** 沿用[分层实角比较](layer.md#一层)的三维最近邻零场单位球面、固定整数 $N\ge5$、偶周期磁化率端点及同温周期热力学极限、W 和 $3/2<\rho<2$ 的宽二荷纪录。先热力学后格距。在主桥首次入真面时的候选列上取 $a>0$，开正侧为 $H$，入口测度为 $\nu$。允许给固定数旧桥的全部微观历史作任意筛选，以筛选后的裸测度总质量归一，要求此总质量有正极限。以下在这份极限上读新增一桥，$Q$ 是参考段，$S$ 是裸测度减去 $Q$ 留下的[正测度](../fock/trigger.md#结论)。写
$$
   S_{fg}[1]=b_0\ell(f)\ell(g),\qquad
          \ell=G\nu,\quad \ell(h)=1,\quad
          E=(\nu,G\nu),\quad b_0 E\le 2/N .
$$
无旧表时 $b_0=a$。只须考虑 $b_0>0$。

## 任意水位的比较

沿[矩阵势](thermal.md#测度和结论)以 $v$ 表定标时间上的非负杀死率，$L(v)$ 表全桥时间对 $v$ 的积分，故逆磁核上加的是 $\alpha v$，$\alpha=1/\sqrt2$。对开集 $D\subset H$，令
$$
      \delta_D=Q_{hh}\{L(\mathbf1_D)>0\}.
$$
这里允许 $D$ 无界或贴近真面。支在 $D$ 内的光滑紧支率 $v$，以及 $v=\infty\mathbf1_D$ 的单调极限均满足
$$
 \begin{aligned}
       G_v(f,g)&=Q_{fg}[e^{-L(v)}],\qquad l_v=G_v\nu,\\
       S_{fg}[e^{-L(v)}]&=b_v l_v(f)l_v(g),\\
       0&\le b_0-b_v l_v(h)^2\le C b_0^{2/3}\delta_D^{1/3},
                      \qquad 0\le1-l_v(h)\le \sqrt{E\delta_D}.
 \end{aligned}                                                       \tag{1}
$$
无穷率下第一行对入口用下节的能量解释，第二行只在 $l_v(h)>0$ 时使用。特别有绝对常数 $\epsilon_0>0$ 使
$$
 \boxed{\qquad
     \delta_D\le\epsilon_0 b_0\quad\Longrightarrow\quad
      b_v\ge b_0/2,\qquad
            |b_v/b_0-1|\le C' (\delta_D/b_0)^{1/3}.
       \qquad}                                                       \tag{2}
$$
无穷率抹去在 $D$ 有正定标时间的轨迹。这里没有把这个事件当作格图上经过 $D$。

事实上 $S_{hh}[e^{-L(v)}]\le b_0$。在[两份率的三次差界 (3)](layer.md#两份标量势作差)取率 $0,v$ 和两端 $h$，右边两份自项都至多 $2b_0$，参考核之差至多 $\delta_D$。得 (1) 中的三分之一次幂。另由 $0\preceq G-G_v\preceq G$ 的二次型 Cauchy 得
$$
      0\le1-l_v(h)\le
         [(h,(G-G_v)h)\,(\nu,(G-G_v)\nu)]^{1/2}.
$$
取 $v_n\uparrow\infty\mathbf1_D$ 时，只需用光滑截断穷竭 $D$。$Q,S$ 两项均有单调极限，$l_{v_n}(h)$ 也有极限。它若不为零，便由 $h,h$ 一项唯一确定 $b_D^\infty=\lim b_{v_n}$，其余窗 $f,g$ 用同一系数。由 $E b_0\le 2/N$ 即得 (2)。若先给出一个内区正势再增加杀死，同一论证只须用该势下的 $G_v,l_v,b_v$ 作起点，并以两份参考核之差代替 $\delta_D$。能量界用 $b_v(\nu,G_v\nu)\le2/N$。

## 迹上的跳率

用[全空间能量](levy.md#让整个开侧的势趋大) $\mathcal E$，$P_D$ 表在此空间到
$$
            \overline{\{Gf:f\in C_c^\infty(D)\}}
$$
的正交投影。对全空间光滑紧支测试 $f,g$ 写
$$
      \mathcal E_D(f,g)=\mathcal E(P_D f,P_D g),\qquad
        \nu_D(f)=\mathcal E(G\nu,P_D f).
$$
即在 $D$ 上保留测试值，外部作最小能量延拓，再对入口取值。特别 $\nu_D$ 不是简单地把 $\nu$ 限在 $D$。它作为测度支在 $\overline D$。

设 $\delta_D\le\epsilon_0 b_0$。取非负、支撑互不相交的上述 $f,g$，允许它们在 $\partial D$ 上不为零。则
$$
 \boxed{\qquad
     b_D^\infty\,\nu_D(f)\nu_D(g)
                \le 16 c_1\,[-\mathcal E_D(f,g)],
       \qquad c_1=1-\tfrac12(N-2)\sup_{v\ge0} b_v(\nu,G_v\nu).
           \qquad}                                                  \tag{3}
$$
上确界取 $H$ 内光滑紧支率。换言之，两个独立扫入位置的乘积测度在对角外受 $D$ 的迹跳率控制。也可仅假设 $l_{\infty\mathbf1_D}(h)>0$ 使用 (3)，这时未保证 $b_D^\infty>0$。

给出传递。令 $B_t=G_{(t/\alpha)\mathbf1_D}$，在 $D$ 作 $L^2$ 积分。对势 $p=G h$ 或 $G\nu$，加势后的解 $p_t$ 极小化
$$
                \mathcal E(z-p,z-p)+t\|z\|_{L^2(D)}^2 .
$$
用内紧区光滑率递增逼近常数率时，极小化式给能量有界。任一能量弱极限按每个固定前项的下半连续性及单调收敛达到极小值，故唯一。局部 $L^2$ 连续嵌入及 $G\nu$ 的能量逼近见[开侧大势](levy.md#让整个开侧的势趋大)。再令 $t\to\infty$ 时，极限被限制在 $D$ 内为零的闭子空间，故为 $(I-P_D)p$。这也给出 (1) 中的入口读法。对 $p_t$ 的势读取可先在 $H$ 内取紧支率及其正核，再单调传递。

反过来令 $u_t=t B_t(f\mathbf1_D)$，则它极小化
$$
                     \mathcal E(z,z)+t\|z-f\|_{L^2(D)}^2.
$$
以 $f$ 自己试探，得 $u_t\rightharpoonup P_D f$，进而
$$
 \begin{aligned}
      t l_{(t/\alpha)\mathbf1_D}(f\mathbf1_D)
                        &=\mathcal E(G\nu,u_t)\longrightarrow \nu_D(f),\\
      t^2 B_t(f\mathbf1_D,g\mathbf1_D)
                        &= -\mathcal E(u_t,g)\longrightarrow-\mathcal E_D(f,g).
 \end{aligned}
$$
第二式用 $fg=0$ 和极小化方程。第一式的非负性说明 $\nu_D$ 是正分布，且对 $D$ 外支撑与 $\overline D$ 分开的测试为零。故有前述正测度。将[一层界 (1)](layer.md#一层)用于这两个限制窗，乘 $t^2$ 即得 (3)。限制窗可以在 $D$ 内先用光滑窗逼近，局部能量对偶界允许 $L^2$ 逼近。无界域也只用固定紧支测试。正核 $t^2 B_t$ 在 $\overline D$ 的分离长方体上有一致局部质量界，故由分离积测试的极限定义有向迹跳率，得到测度解释。

## 少去的两类区域

若 $D$ 与 $\operatorname{supp}h$ 距离至少 $R$，或 $D$ 的直径至多 $r$，分别有
$$
     \delta_D\le \|h\|_1^2 G(R),\qquad
     \delta_D\le \frac{\|p_h\|_\infty^2}{G(r)},\qquad p_h=Gh .        \tag{4}
$$
确实对紧支 $v$ 置 $\lambda_v=\alpha v G_v h$，则
$$
    G\lambda_v=p_h-G_vh,\qquad
         G(h,h)-G_v(h,h)=\int p_h\lambda_v .
$$
$\int\lambda_v\le\|h\|_1$，因为从给定起点按势核 $\alpha G$ 的参考过程在率 $v$ 下被杀的概率等于 $\alpha G_v v\le1$，再用对称性。若直径至多 $r$，在 $D$ 取一点便得 $G(r)\int\lambda_v\le\|p_h\|_\infty$。径向单调及单调极限即证 (4)。势核在无穷远趋零，在原点发散。

因此任意远移半空间 $D=\{x_1>R\}$ 上均可用 (3)，且 $b_D^\infty\to b_0$。所有充分小的开球也可用，包括贴近真面的球。这些结论未要求二荷平方局部可积。整个原开侧 $H$ 可能有 $\delta_H=G(h,h)$，此时 (2) 无法保证正底。
