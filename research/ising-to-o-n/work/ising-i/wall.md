# 同址镜边的开迹局部时间

考虑有限铁磁 XY 图 $H$ 和一份同耦合的镜像 $H'$，仅在 $x\in H$ 与它的镜点 $x'$ 间接入强度 $J_x\ge0$ 的边。两半没有公共顶点，其他跨面边均不存在。三维最近邻模型关于半格点平面的反射属于这一类。设 $a,c\in H$ 为不同顶点，$b=a',d=c'$。采用[镜像双轨](rail.md)的 $u,v,\chi_\pm,I$。记**单独半图**的 $a,c$ 二点函数为 $g>0$。

## 一条带指数倾斜的路径

对任意这样的图，有正测度 $\mu$，其上定义一条从 $a$ 至 $c$ 的开迹 $\gamma$ 和顶点局部时间 $0\le L_\gamma(x)\le1$，只在 $\gamma$ 上为正。写
$$
\ell_\gamma=\sum_x J_x L_\gamma(x),\qquad
W(s)=\int e^{s\ell_\gamma}\,d\mu .
$$
则
$$
\boxed{\quad W(1)=\chi_+,\qquad W(-1)=\chi_-,\qquad
 W(0)^2\le u^2-v^2.\quad}
\tag{1}
$$
取概率 $dP_+=e^{\ell_\gamma}d\mu/\chi_+$，有
$$
\frac{u-v}{u+v}=\mathbb E_+e^{-2\ell_\gamma},\qquad
P_+(\ell_\gamma\le r)\le e^{2r}\frac{u-v}{u+v}.
\tag{2}
$$
于是 $\chi_-/\chi_+\ge \exp(-2\sum_x J_x)$，用 $2|I|\le u^2+v^2$ 即得总镜边强度有界时
$$
4I^2\le\exp(2\sum_x J_x)\,\chi_+^3\chi_- .
$$
更一般地，只要 $P_+(\ell_\gamma\le r)\ge p>0$，右侧常数可换为 $e^{2r}/p$。在镜边数量随截面增长时，总强度界不一致。

## 共同的三个零镜边试验

设 $z_x=e^{i\theta_x}$。用独立圆周 Haar 变量 $\psi_x,\varphi_x$ 表示两半角 $\psi_x+\varphi_x,\psi_x-\varphi_x$。写 $X=\cos\varphi,Y=\sin\varphi$ 及 $C_x=X_x^2-Y_x^2$。记未加镜边时两半的独立 Gibbs 期望为 $\langle\cdot\rangle_0$，镜边配分比为
$$
V=\left\langle e^{\sum_x J_x C_x}\right\rangle_0 .
$$
用 $\langle\cdot\rangle$ 记加边后归一化期望，$A=\cos(\psi_a-\psi_c)$，直接有
$$
\chi_+=2\langle A X_a X_c\rangle,\quad
\chi_-=2\langle A Y_a Y_c\rangle,\quad
2I=8\langle X_aY_a X_cY_c\rangle .
\tag{3}
$$

采用[实坐标的配对与 Dirichlet 分配](../sector/residue/fold-moment.md#镜面角差的正表示)，在两个独立的半图上做以下三种展开，归一化后分别记作 $E_0,E_1,E_2$。

* 无插入。
* 插入 $2A X_a X_c$，在 $a,c$ 各添一条带标号的 $X$ 腿。改为两条 $Y$ 腿时，在无镜边下未染色的配对分布相同。
* 插入 $8 X_aY_a X_cY_c$，在 $a,c$ 各添一条 $X$ 腿和一条 $Y$ 腿。

三者的总质量分别是 $1,g,g^2$，最后一项来自独立两半各自给 $g$。为明确正性，将每个半图边及其镜像合并为 $2K_{xy}\cos(\psi_x-\psi_y)(X_xX_y+Y_xY_y)$ 的指数，其中 $K$ 为半图耦合。逐边按重数展开。$\psi$ 积分包括可能的 $A$，均为余弦乘积的常数 Fourier 系数，非负。各点 $X,Y$ 单项只有各色均为偶次时才有非零积分。若颜色半度为 $k,l$，积分为
$$
\frac{(2k-1)!!(2l-1)!!}{2^{k+l}(k+l)!}.
$$
分子用同色配对实现，因此除指定外腿相连的路径外，各闭圈的颜色是独立公正符号。一次试验中只有一条 $a,c$ 开迹，二次试验中恰有两条，分别记作 $P,Q$，依次强制为 $X,Y$ 色。即使两条路径有公共顶点也保留各个配对段的独立标签。

在每点给所有配对段和一个空位取 $\operatorname{Dirichlet}(1,\ldots,1)$ 权。在一条迹 $\lambda$ 上，把属于该迹的各段权相加，记为 $L_\lambda(x)$，另记空位权为 $L_0(x)$。把空位权按独立 $\operatorname{Beta}(1/2,1/2)$ 比例分到两色，总 $X$ 权就服从 $\operatorname{Beta}(k+1/2,l+1/2)$，恰是上述单项下 $X^2$ 的条件分布。因此 $C_x$ 的插入相当于
$$
\sum_{\lambda}\epsilon_\lambda L_\lambda(x)+A_x L_0(x),
$$
其中 $X,Y$ 的迹符号为 $+1,-1$，$A_x$ 是独立反正弦变量。对所有闭圈颜色和空位变量取平均，定义
$$
M=\prod_{\lambda\text{ 闭圈}}\cosh(\ell_\lambda)\,
    \prod_x I_0(J_x L_0(x)),\qquad
\ell_\lambda=\sum_x J_x L_\lambda(x).
$$
所有乘积在三个试验各自的配对和局部时间上求值。于是
$$
\boxed{\begin{aligned}
V&=E_0 M,\\
V\chi_\pm&=g E_1[M e^{\pm\ell_\gamma}],\\
2VI&=g^2 E_2[M\cosh(\ell_P-\ell_Q)] .
\end{aligned}}
\tag{4}
$$
最后一式可先取 $e^{\ell_P-\ell_Q}$，再由端头处两色同时交换的对称性取平均。每个被积项均不超过 $\exp(\sum J_x)$，各展开绝对收敛。取 $d\mu=(g/V)M\,dP_1$ 即得 (1) 与 (2)。

## 各层的使用次数

若 $J_x=\beta$ 仅在集合 $S$ 上非零，则 $\ell_\gamma\le \beta |\gamma\cap S|$，右边按不同顶点计数。在一族图上若
$$
\frac{u-v}{u+v}\le\frac Cn ,
$$
则每个 $0<\delta<1$ 都有
$$
P_+\!\left(|\gamma\cap S|\le\frac{1-\delta}{2\beta}\log n\right)
\le Cn^{-\delta}.
\tag{5}
$$
这也适用于在同一尺度先对 $a,c$ 作任意相同非负权混合再形成 $\chi_\pm$ 的比值。多个端头时按 $g M e^{\ell_\gamma}/V$ 的总质量混合，不能给每个端头对等量的归一化概率。

特别地，在平直半格点镜面，两点位于相对镜面保持固定正深度的宏观位置和紧邻镜面的层时，[核的分离差分界](../ward/flux/gap.md)给出 $u-v\lesssim \chi_n/n^4$，其中 $\chi_n$ 是半径 $n$ 盒的三维易感率。若在所取的尺度列上另有 $u+v\gtrsim \chi_n/n^3$，例如[二点纪录尺度](../os/reflection.md#易感率和平方泡图)上的有界比例位置，就满足 (5) 的假设。这里可先取每个 $n$ 下足够大的对称有限盒，使这两个不等式均保留一个常数因子，随后应用有限图结论。

## 待证的比较

由 (1)，若能证明
$$
(E_0 M)\, E_2[M\cosh(\ell_P-\ell_Q)]
\le C\, E_1[M e^{\ell_\gamma}]\,E_1 M ,
\tag{6}
$$
即有 $2I\le C\chi_+ W(0)\le C\chi_+\sqrt{\chi_+\chi_-}$。这将给出同址镜边的强式估计。在 $J=0$ 处 (6) 取等，$C=1$。但 $E_2$ 的两条迹共享一个配对环境，不能把它们当成两次独立 $E_1$。即使忽略 $\cosh$ 因子，各种试验中的闭圈权 $M$ 也会随开迹的加入改变。上述表示没有证明一般 (6)。

## 沿迹的首个标记

将 $\gamma$ 定向为从 $c$ 到 $a$，保留在同一顶点的每段的 Dirichlet 权，并把每段看成一小段具有相应长度的区间，依次串起。给定 $P_+$ 的整个样本，在属点 $x$ 的区间上独立按每单位长度 $2J_x$ 放置 Poisson 标记。空位和闭圈上不放标记。用 $N$ 记总数，$F,L$ 记至少有一个标记时首、末标记的所属点。则
$$
\boxed{\begin{aligned}
\chi_+ P_+(N=0)&=\chi_-,\\
\chi_+ P_+(N\ge1,F=x)
&=2J_x\,\big\langle
[\sin(\theta_a-\theta_d)-\sin(\theta_a-\theta_c)]\,
\sin(\theta_x-\theta_{x'})\big\rangle .
\end{aligned}}
\tag{7}
$$
这里 $P_+$ 包括独立的标记抽样。特别是方括号乘积的期望非负，对 $J_x=0$ 可从正耦合取极限。由[四点角流上界](../os/direction.md)的 (5) 和[荷 Wick 界](../sector/matching.md)，有
$$
\chi_+ P_+(N\ge1,F=x)
\le J_x(G_{ax}+G_{ax'})(G_{cx}+G_{cx'}).
\tag{8}
$$

**证明。** 第一式是 (2)。写 $S_x=\sin(\theta_x-\theta_{x'})=2X_xY_x$。第二式内的期望等于 $2\langle A X_aY_c S_x\rangle$，因 $\psi\mapsto-\psi$ 消去奇项。展开此期望，$Y_c$ 必与 $Y_x$ 配成一条路径，$X_x$ 必与 $X_a$ 配成另一条。删掉 $x$ 处两条外腿并将其余的两个半边对接，就得到一条 $c$ 到 $a$ 的路径，在 $x$ 有一个指定段。若某个外腿直接接到端头，这条半边就包括端头本身。反过来，在任一这样的指定段上断开路径，前段染成 $Y$，后段染成 $X$。闭圈均不变。这是带标号配对之间的双射。

假设删去两腿后在 $x$ 共有 $k$ 个配对段。恢复插入时，$S_x$ 带来的系数二与配对分母之比 $1/[2(k+1)]$ 合并为 $1/(k+1)$。插入前后该点 Dirichlet 律的常数密度分别为 $k!$、$(k+1)!$，因而恢复插入正好是在原指定段上按长度测度积分一次切断位置。在该位置之前，$\gamma$ 的颜色从 $X$ 变为 $Y$，故与 $P_+$ 的权比为 $\exp(-2\ell_{\rm 前段})$，其中前段包括指定段在切断位置以前的部分。乘 $2J_x$ 后便是首个标记在此位置的密度。对全部指定段和其余数据求和得 (7)。

允许 $a=c$，此时把两条端腿仍视为带有不同标签，短至仅含一个配对段的路径也由同一双射处理。此时 $\chi_+=1+G_{aa'}$，(7) 的第二式给出**镜面角流本身的概率表示**
$$
2J_x\langle\sin(\theta_a-\theta_{a'})\sin(\theta_x-\theta_{x'})\rangle
=(1+G_{aa'})P_+(N\ge1,F=x).
\tag{9}
$$
总和为 $2G_{aa'}$，对应镜面的 Ward 通量。

## 两个分开的标记点

对 $x\ne y$ 写 $H(x,y)$ 为 $N\ge2$ 且 $\{F,L\}=\{x,y\}$ 的事件。用 $C(x,y)$ 记在路径上相邻的两个标记恰分别属于 $x,y$ 的次数，两种顺序都计。则
$$
\begin{aligned}
\chi_+ P_+(H(x,y))
&\le 8 J_xJ_y\langle A Y_aY_c S_x S_y\rangle,\\
\chi_+\mathbb E_+ C(x,y)
&\le 8 J_xJ_y\langle A X_aX_c S_x S_y\rangle .
\end{aligned}
\tag{10}
$$
在第一式右侧展开中，$X_x$ 必与 $X_y$ 连接。若两条 $Y$ 端腿分别连到 $x,y$，沿上面的双射在 $x,y$ 各接回一个指定段。在两处切断点的外侧为 $Y$ 色，其余为 $X$，这给出两外段没有标记、中间的标记任意的权。第二式对调两色，$Y_x$ 和 $Y_y$ 相连，切断点之间为 $Y$，恰给出中间无标记而两外段任意的权。此时在一条带标记的样本上可能有多个相邻标记对，故左边取次数的期望。两式中另一种连接是端腿彼此直接相连，$x,y$ 之间的插入自成两条路径。直接舍去这一非负项得到 (10)。对端腿同址的情形证明不变。

## 整点镜面的局部比较

也可在点镜面 $S$ 上把实际通量与同址镜像角流互相比较。设两半仅通过 $S$ 相接，$a,c$ 在同侧，$b=a'$，$c'$ 为 $c$ 的镜像，$c$ 有一条强度 $\beta>0$ 的法向边通向固定点 $d\in S$。置
$$
S_y=\sin(\theta_y-\theta_{y'}),\qquad
B_c=\tfrac12\left[\sin(\theta_c-\theta_d)+\sin(\theta_d-\theta_{c'})\right].
$$
假定度数、耦合有上界，且法向边耦合有正下界。下式的常数仅依赖这些界，
$$
\boxed{\quad 0\le\langle S_a B_c\rangle
\asymp\langle S_a S_c\rangle .\quad}
\tag{11}
$$
允许两者同时为零。反射使 $\langle S_a B_c\rangle=\langle S_a\sin(\theta_c-\theta_d)\rangle$。[触面迹的近面估计 (15)](../sector/residue/fold-moment.md#近面层的通量与访问)给出 $\langle S_aS_c\rangle\lesssim \langle S_a B_c\rangle$，这里补反向。

在 (3) 的角变量中，镜点 $d$ 取 $\varphi_d=0$、$\psi_d=\theta_d$。法向边与其镜像贡献 $\exp(2\beta\cos(\psi_c-\psi_d)X_c)$。两个插入分别是
$$
S_a=2X_aY_a,\qquad B_c=\cos(\psi_c-\psi_d)Y_c .
$$
展开全部耦合并固定 $X,Y$ 两色次数。镜点相接的边只能取 $X$。$\psi$ 积分为余弦乘积的零次系数，$\varphi$ 各点积分非零则均为偶幂，两种目标读数都逐项非负。

以 $\langle S_a B_c\rangle$ 的未归一化正项为权，$R$ 记 $c$ 点的入射边总展开次数，不含外插入，$n$ 记其中该法向边的次数。此权下 $\mathbb E R\le C$ 一致成立。确实，若一边一种颜色次数为 $m\ge2$，删去两份该色后仍是合法幂次，$\varphi$ 的积分不减。$\psi$ 的余弦乘积包括 $B_c$ 的余弦在内，删去两份后各点度仍为偶，其平衡定向数不小于指定两端散度 $\pm2$ 的定向数。后一点可在两端外先配对，其余贯通段取中心二项系数，见[同文式 (18)](../sector/residue/fold-moment.md#未加权近面访问次数)。故 $\psi$ 积分也不减。由指数系数可得 $m(m-1)W(m)\le C_0 W(m-2)$，其中 $W$ 是固定其余次数的该项权。求和并用 $m\le1+m(m-1)$，再对有限种入射边与颜色求和即可。

现在改用 $S_c/2=X_cY_c$ 替代 $B_c$，同时把 $n$ 加一。$\psi$ 积分不变，$\varphi$ 单项仅多 $X_c^2$ 因子。设原单项在 $c$ 的两种指数为 $2k,2l$，则该点积分比为
$$
\frac{2k+1}{2k+2l+2}\ge\frac1{R+5},
$$
其中允许 $a=c$，外插入在 $c$ 至多有三个坐标。系数比为 $2\beta/(n+1)$。此操作可由次数向量唯一逆回，故在原读数为正时
$$
\frac{\langle S_a S_c\rangle}{2\langle S_a B_c\rangle}
\ge 2\beta\,\mathbb E\frac1{(R+5)^2}
\ge \frac{2\beta}{(\mathbb E R+5)^2}.
$$
这证明 (11)。

相同删除估计还给出近邻移动界。若 $c,y$ 均在内侧且相邻，该边耦合有正下界，则 $\langle S_a S_c\rangle\asymp\langle S_a S_y\rangle$。确实，从 $S_c$ 改到 $S_y$ 时在 $cy$ 上各添一份 $X,Y$ 色，$c$ 处幂次不变，$y$ 处多 $X_y^2Y_y^2$，该点积分比至少是入射次数加常数后的负二次幂。$\psi$ 积分多两份同边余弦，常数 Fourier 项已保留原积分的一半。两色系数代价也是入射次数加常数的至多二次方。用上述一致一阶矩和 Jensen 即得一个方向，交换 $c,y$ 即得反向。

## 对三维尺度判据的含义

对整点镜面有限盒，把每个镜点拆成分别归属两半的两点，镜面内边权各分一半。各镜点对间接一条强度 $K$ 的同址镜边。先固定盒子再令 $K\to\infty$，单独归一化的 $e^{K\cos\theta}$ 集中于零，有限其余权连续且有界，故收敛到共用镜点的原读数。于是若同址镜边的
$$
4I^2\le C\chi_+^3\chi_-
$$
在此列有与 $K$ 和盒子无关的常数，则 (11) 给出[镜面通量的尺度判据 (2)](../os/plane.md#尺度回推)。具体地，取该文的 $u=G_{ac},v=G_{bc},h=G_{ad}$，$I$ 用 $a,b,c,c'$。则 $\chi_\pm=u\pm v$ 且 $u+v\lesssim h$，后一式由固定格步移荷或相邻两点的正下界与 Ginibre 得出。于是实际通量的平方至多为 $C' h^2 (u^2-v^2)$。由所链文的迭代，这足以使三维 $\beta_\chi\le\beta\le\beta_m$ 上的全尺度易感率满足 $\chi_R\gtrsim R^{3/2}$。目前只有[双轨图](rail.md)和[单一接点](injection/seam.md)等特殊几何的相应一致界，有限总强度的指数常数不能传至此极限。

## 所有坐标面的绝对通量

这里回到三维最近邻全格的零场自由态，记 $G(a,b)=G_{ab}$、$g(r)=G(0,re_1)$。任取一对格点 $a,b$，给每条定向边 $e=(x,y)$ 写
$$
\mathcal I_{ab}(e)=\beta\langle\sin(\theta_a-\theta_b)\sin(\theta_x-\theta_y)\rangle.
$$
对坐标半格点面 $H$，记 $b^*$ 为 $b$ 的镜点。若 $a,b$ 不在同侧，把穿面边先定向为从 $a$ 侧到 $b$ 侧。则
$$
\begin{array}{ll}
a,b\text{ 在异侧}&\mathcal I_{ab}(e)\ge0,\quad
\sum_{e\pitchfork H}\mathcal I_{ab}(e)\le G(a,b),\\[2mm]
a,b\text{ 在同侧}& |\mathcal I_{ab}(e)|\le\mathcal I_{a b^*}(e),\quad
\sum_{e\pitchfork H}|\mathcal I_{ab}(e)|\le G(a,b^*).
\end{array}
\tag{12}
$$
第二行穿面边朝离开共同一侧定向。若 $g(r)\to0$，则第一行的和为**等号**，第二行的有符号和为零。

证明先取对称自由盒，用 (7) 或[穿面流的折叠正性](../ising-iii/current.md#有限盒中的正性与总和)。对同侧的 $a,c$，$\mathcal I_{a c^*}-\mathcal I_{ac}$ 在每条穿面边上非负。交换 $a,c$ 并作镜像反射得 $\mathcal I_{a c^*}+\mathcal I_{ac}\ge0$。因此 $\mathcal I_{a c^*}\ge |\mathcal I_{ac}|$。对整个穿面边集求和时，分部积分给出异侧总和等于 $G(a,c^*)$，也可由 (7) 的首标记总质量和反射得到。对任意有限部分和取自由极限，再放开有限集即得 (12)。

为证无逃逸，固定所求平面 $H$，在其一侧截取长度和横截边长都趋于无穷的长方盒，以 $H$ 为一个端面。每个有限长方盒的边界通量由 Ward 恒等式给出，若只含 $a$ 则为 $G(a,b)$，若含两个端头则为零。其余五个面在足够大时均不分隔两端，由 (12) 各自的绝对通量至多为 $G(a,b^*_{H'})$，这里 $H'$ 为该面的整张平面。由[二点位置比较](../infrared/scale.md)及 $g(r)\to0$，这些上界都趋零。故原平面取极限时没有通量损失。在 $\beta\le\beta_m$，所需的 $g(r)\to0$ 由[红外上界的延拓](../infrared/sharpness/extension.md)保证。这个论证也适用于[镜面通量的尺度判据](../os/plane.md)，无须假设易感率除以半径平方沿某列趋零。

## 低于磁化阈值的全空间可和性

写 $R=|a-b|_\infty\ge1$。将每条边按正坐标方向计一次，由 (12) 有
$$
\boxed{\quad
\sum_e |\mathcal I_{ab}(e)|
\le C\left[R g(R)+\sum_{k\ge R}g(k)\right].\quad}
\tag{13}
$$
确实分隔面的数目为 $|a-b|_1\le3R$。任意不分隔的面，反射使法向距离增加而切向距离不变。若该面到较近端头的法向距离为 $j+1/2$，则 $|a-b^*|_\infty\ge\max(R,2j+1)$。每个 $j\ge0$ 只有至多六个这样的面，使用 $G(a,b^*)\le g(|a-b^*|_\infty)$ 即得。

[全部内壳的温度微分界 (1)](../os/temperature.md#结论)给出 $\beta<\beta_m$ 时 $\sum_k g(k)<\infty$，因为 $g$ 递减，二进求和即可。故 (13) 右端有限且在 $R\to\infty$ 时趋零，甚至有
$$
\sum_e \mathcal I_{ab}(e)\,(y_e-x_e)=(b-a)G(a,b)
$$
的绝对收敛公式，其中 $x_e,y_e$ 是按正向计数的首尾点。该式按每个坐标面的有符号通量直接相加。

特别取 $a=0,b=e_j$，记 $s_i(x)=\sin(\theta_x-\theta_{x+e_i})$。对 $0<\beta<\beta_m$，电流二点具有
$$
\sum_x |\langle s_j(0)s_i(x)\rangle|<\infty,\qquad
\beta\sum_x\langle s_j(0)s_i(x)\rangle=\delta_{ij}g(1).
$$
所以零场相位曲率核
$$
K_{ji}(x)=\beta\delta_{ij}\mathbf1_{x=0}g(1)-\beta^2\langle s_j(0)s_i(x)\rangle
$$
的 Fourier 变换连续且在零频率为零。这里的可和性没有直接延拓到 $\beta_m$。即使对 $\beta<\beta_m$，这个结论也没有给出零频处关于三个方向一致的正幂次模。

## 三维矩形的净流方差

以下推论来自[二维直角路径](planar.md#直角路径)的三维版本。用无源单份 Fourier 整数流 $k$，每条正向边的有符号整数为 $k_e$，在有限自由盒上满足 $\operatorname{div}k=0$ 且权为 $\prod_e I_{k_e}(\beta)$。由相位求导，二点协方差的自由极限正是上面的 $K_{ij}$。取水平半格点面上的 $N\times M$ 长方形，$F$ 是垂直穿过它的 $NM$ 条正向边。记
$$
V_{N,M}=\lim_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_\Lambda\left(\sum_{e\in F}k_e\right)^2 .
$$
对所有 $0<\beta\le\beta_m$ 有
$$
\boxed{\quad
 c_\beta(N+M)\le V_{N,M}
 \le C_\beta (N+M)\left(1+\sum_{j=1}^{\max(N,M)}g(j)\right).
 \quad}
\tag{14}
$$
故 $\beta<\beta_m$ 时方差与周长同阶，$\beta=\beta_m$ 时上界至多多一个对数。

下界由[相位曲率单调性 (2)](../lee/phase/rayleigh.md#任意偏移的比较)。沿长边取 $\max(N,M)$ 个互不共享顶点的单位方格，每个方格有一条穿面边属于 $F$，相对的一条在矩形外，相邻方格位于平行的不同竖直平面。只留这些方格时，各自的整数环流独立，单个方差由 $I_j(\beta)^4$ 归一化后给出，严格为正。取相位方向为 $\mathbf1_F$，加回其余边后方差不减。

上界取 $F$ 为长方盒的底面，高度 $R=\max(N,M)$。由无源性，其通量等于其余五个面按适当方向计算的总通量。用底面和这五个面作协方差，先固定矩形取无限体积极限。上面与底面各对平行边的绝对和由 (12) 至多为 $C_\beta NM g(2R-1)$，因每条底边到上面所在镜面的最近端点距离为 $R-1/2$。该项由红外上界至多为 $C_\beta (N+M)$。

任一侧面和底面的配对中，每个给定相对位移的重数至多为它们公共棱的长度。因为位移已确定垂直公共棱的两个坐标，只剩沿棱一起移动的自由。各位移的最大范数至多 $R+1$。对某种固定边的读数，将 (12) 只在距该边 $R+2$ 以内、垂直于目标边的各平面上求和，得到这些位移的协方差绝对和至多为 $C_\beta(1+\sum_{j\le R}g(j))$。乘上棱长再求和即得 (14)。

特别对共面平行键令
$$
C(z)=\beta^2\langle s_3(0)s_3((z,0))\rangle,\qquad z\in\mathbb Z^2.
$$
由 (12)，$C\ge0$ 且 $\sum_z C(z)=\beta g(1)$。因此
$$
\frac{V_{N,N}}N
=\sum_{z\in\mathbb Z^2}C(z)
\frac{N^2-(N-|z_1|)_+(N-|z_2|)_+}{N}
\uparrow\sum_z|z|_1 C(z).
$$
每个系数在 $N\le |z|_\infty$ 时为 $N$，此后为 $|z|_1-|z_1 z_2|/N$。所以 $0<\beta<\beta_m$ 时共面电流二点的空间一阶矩**有限且严格为正**，同时给出正方形通量方差除以边长的极限。这一极限是否在 $\beta_m$ 有限仍未由 (14) 决定。
