# 端标签的谱分离与第二个热流谱值

**研究推导，待复核。** 取[两端权的指定混合律](area.md#一个指定的混合律)，仍记
$$
     q=\log\frac{\mathcal Z_{00}\mathcal Z_{11}}
                         {\mathcal Z_{01}\mathcal Z_{10}}\ge1,\qquad
     \epsilon=e^{-q/2},\qquad c=\frac{1-\epsilon}{1+\epsilon}.
$$
共同柱左右端相隔 $L$ 步，截面点数至多为 $S$。在普通长短自由柱中，可以把外接段积分成端权，也可以保留全部外接段，只开关各自的接入边。两个取法给出不同的混合律，各自满足以下结论。

## 结论

取混合律 $\mu$ 的标量生成元
$P=-\Delta+\nabla V\cdot\nabla$，$V$ 是相对乘积均匀球面测度的负对数密度。将左右标签的条件均值记为 $F,G$。在任一同时包含 $F,G$ 的零均值闭不变子空间上，记 $P$ 的首两个特征值为 $\lambda_1,\lambda_2$，按重数计。在普通自由柱上可限制在整体 $O(N)$ 不变函数内。若 $L\ge C\log(2S)$，则
$$
     \boxed{\qquad
        \lambda_1\le \frac{C\epsilon}{L^2}
                 \exp[-a L\min(1,\sqrt{\lambda_2})] .
                \qquad}                                             \tag{1}
$$
若两端反射对应，且子空间也在反射下不变，则 $\lambda_1,\lambda_2$ 还可以分别换成反射偶、奇扇区的首值，不需要预设二者的次序。常数可依赖 $N,\beta$ 和图的度数上界。估计在有限图上成立。

以下只用四图交比、两端对数权差的梯度界
$$
   \|\nabla\log(f_0/f_1)\|^2+\|\nabla\log(g_0/g_1)\|^2\le C S
$$
以及柱内的最近邻作用。梯度界对保留外接段的真实柱直接由接入边求导得到，积分掉外接段时对每个梯度分量取条件期望即可。无需对端权同侧的 Hessian 假设与截面无关的范数上界。

## 向量场的波方程

在切向量场上用
$$
       \mathcal H=\nabla_\mu^*\nabla+\mathrm{Ric}+\nabla^2 V .
$$
由[散度分部](witten.md#空间块内的热流)，$\mathcal H$ 非负，且 $\mathcal H\nabla h=\nabla P h$。将向量场按**输出点**所在层作正交直和，两端所有附属点各自并入端层。把 $\mathcal H$ 的各个层对角块记成直和 $D$，其它块之和为 $B$。连接拉普拉斯项不混合各点的输出，故 $B$ 只来自层间 Hessian，只有紧邻层之间可能非零，且 $\|B\|\le C_\beta$，因为每点只读固定个数的近邻。$D=\mathcal H-B$ 自伴，各层压缩非负，故 $D\ge0$。这些算子在有限图的紧流形上按标准椭圆自伴实现，减去有界的 $B$ 不改定义域。

记 $Q_0,Q_L$ 为输出的左右端投影。存在固定 $b,a_0>0$，对 $|r|\le bL$ 有
$$
        \|Q_0\cos(r\sqrt{\mathcal H})Q_L\|
                               \le C e^{-a_0 L}.                     \tag{2}
$$
事实上，记 $C(r)=\cos(r\sqrt{\mathcal H})$，$r\ge0$，用波方程的积分形式
$$
 C(r)=\cos(r\sqrt D)
        -\int_0^r\frac{\sin((r-s)\sqrt D)}{\sqrt D}\,B C(s)\,ds .
$$
在 $D$ 的零谱处用连续延拓。正弦因子的范数至多 $r-s$，且两个 $D$ 的函数都不混合各层。迭代后恰含 $n$ 次 $B$ 的项范数至多
$\|B\|^n r^{2n}/(2n)!$，余项也有同样上界。投至两端时 $n<L$ 的项全消，故用 $(2n)!\ge(2n/e)^{2n}$ 并取 $b$ 充分小即得 (2)。

端标签满足
$$
   \mu F=\mu G=0,\quad |F|,|G|\le1,\quad \mu(FG)=c,\quad
   \mu|\nabla F|^2+\mu|\nabla G|^2\le C S\epsilon .                  \tag{3}
$$
末式用 $\nabla F=\tfrac12(1-F^2)\nabla\log(f_0/f_1)$，以及
$\mu F^2\ge c^2$ 和 $1-c^2\le4\epsilon$，右端同理。以下内积均按 $\mu$。由梯度交换及 (2)，
$$
    |(F,P\cos(r\sqrt P)G)|
      = |(\nabla F,\cos(r\sqrt{\mathcal H})\nabla G)|
      \le C S\epsilon e^{-a_0 L}.
$$
交换可在标量特征基上逐项验证，再用梯度平方可积。对 $r$ 积分两次，得到
$$
        |(F,\cos(r\sqrt P)G)-c|
                     \le C L^2 S\epsilon e^{-a_0 L}.
$$
只要 $L\ge C\log(2S)$，前两式右侧分别至多为
$\delta/L^2,\delta$，其中 $\delta=C\epsilon e^{-a_1 L}$，$a_1>0$ 固定。增大长度下限可令 $\delta\le c/8$。

## 正滤波与两段谱

任取整数 $m\ge1$，令 $t=bL/(2m)$，置
$$
       \phi_m(z)=\left(\frac{\sin(t\sqrt z)}{t\sqrt z}\right)^{2m}.
$$
它取值在 $[0,1]$ 中，是 $2m$ 个独立 $[-t,t]$ 上均匀变量之和 $r$ 给出的 $\cos(r\sqrt z)$ 的平均。因而
$$
    |(F,\phi_m(P)G)-c|\le\delta,\qquad
    |(F,P\phi_m(P)G)|\le\delta/L^2.                                 \tag{4}
$$
取 $m=1$。对所有 $z\ge0$ 有
$$
     1-\phi_1(z)\ge a_2\min(1,L^2z),\qquad
                 \phi_1(z)\le \min(1,C/(L^2 z)).
$$
由 (4) 的第一式及 $\|F\|,\|G\|\le1$，有
$\sup_{z\ge\lambda_1}\phi_1(z)\ge c-\delta$。若 $\epsilon$ 足够小，由第一条逐谱界得 $\lambda_1\le C\epsilon/L^2$，否则由 $c\ge\tanh(1/4)$ 和第二条同样得到。反射情形下，写 $F_\pm=(F\pm G)/2$，则
$$
      (F,\phi_m(P)G)
            =(F_+,\phi_m(P)F_+)-(F_-,\phi_m(P)F_-).
$$
可只用第一项估计上界，故偶扇区也有相同的单谱结论。

现在令 $d=\min(1,\sqrt{\lambda_2})$。若 $Ld$ 有固定上界，(1) 已证。否则取
$m=\lfloor b L d/8\rfloor$，可设 $m\ge2$ 且 $m\asymp Ld$。对 $z\ge\lambda_2$ 有 $t\sqrt z\ge4$，从而
$$
      \phi_m(z)\le 4^{-2m},\qquad
      z\phi_m(z)\le t^{-2}4^{2-2m}\le C L^{-2} e^{-a_3 Ld}.         \tag{5}
$$
用 $Q$ 表示 $P$ 在所选子空间的 $[\lambda_2,\infty)$ 谱投影。由 (4) 的第一式和 Cauchy，
$$
   (F,\phi_m(P)F)\ge(c-\delta)^2,\qquad
   \|QF\|^2\le\frac{1-(c-\delta)^2}{1-4^{-2m}}\le C\epsilon .
$$
对 $QG$ 同理。故在 (4) 的第二式中，$Q$ 谱段的贡献由 (5) 控制在 $C\epsilon L^{-2}e^{-a_3 Ld}$ 以内。另一方面，(4) 第一式中剔去 $Q$ 谱段后，余下内积至少为 $c-\delta-4^{-2m}\ge c/2$。余下谱段因而非空，且只能有 $\lambda_1$ 这一个特征值。其第二式内积恰为第一式的 $\lambda_1$ 倍，得到 (1)。

反射情形改用奇扇区首值定义 $d$。此时 $\|F_-\|^2\le(1-c)/2\le\epsilon$，故奇扇区在第二式的贡献同样由 (5) 控制。偶扇区在第一式的贡献至少为 $c-\delta$，在第二式的贡献至少为这个数乘偶扇区首值，结论相同。

若有[固定中心异常的交比](../centerstep/posterior.md#保留对数交比所需的投影距离)，则 $\epsilon\le e^{-c' L\log L}$。这里没有排除混合律的谱值小到 (1) 所要求的程度，也未将混合律的慢模移到单个自由柱上。

## 同一张最近邻图上的两谱限制

改回普通长短自由柱，保留两端全部外接段。将左右各 $S$ 条接入边的强度分别设为 $u\beta,v\beta$，$0\le u,v\le1$，记归一律为 $\mu_{u,v}$。这是**单张最近邻零场铁磁图**。外接段自己的作用对所有参数都保留。此节的 $P$ 随参数按该图定义。设 $q\ge1$，$L\ge C\log(2S)$，则存在一对参数，使该图整体 $O(N)$ 不变的零均值扇区上有
$$
  \boxed{\quad
    \lambda_2\le\frac{C}{L^2}\log^2\!\left(2+\frac{S}{q}\right)
       \quad\text{或}\quad
    \lambda_1\le\frac{C}{L^2}\exp[-a L\sqrt{\lambda_2}] .
       \quad}                                                        \tag{6}
$$
特别地，同一张图上
$$
        \sqrt{\lambda_1\lambda_2}
                   \le\frac{C}{L^2}\log^2\!\left(2+\frac{S}{q}\right).
                                                                    \tag{7}
$$
第二个分支用 $x e^{-a x/2}$ 在正半轴有界即可。这里允许部分接入边取中间强度，未要求普通等强自由长方体本身有此性质。

此节用 $F,G$ 表左右接入处各自的 $\beta\sum_{i\sim j}x_i\cdot x_j$，并减去各自均值。令 $W=\|F\|\|G\|$，$k=(F,G)$。如[双参数估计](area.md#两个热流谱值的必要条件)，有
$$
             \int_0^1\!\!\int_0^1 k\,du\,dv=q,\qquad
             \int_0^1\!\!\int_0^1 W\,du\,dv\le C_0 S .
$$
于是至少有一组参数满足 $k\ge q/2$ 且 $k\ge q W/(4C_0S)$。否则把积分按 $k<q/2$ 和其余部分分开估计，得到 $q\le3q/4$。固定这样的一组。

还可先设 $\lambda_2\le C$。事实上对任意实系数 $v_0,v_1$，在两组接入边上固定公共柱一侧的自旋和绝大部分外接点，只留下各组外接面上同一棋盘色的点。这些点给定其余后独立，且每点密度相对球面均匀律有固定正下界，故
$$
      \mu_{u,v}(v_0 F+v_1 G)^2\ge c_\beta S(v_0^2+v_1^2).
$$
它们的梯度平方积分上界为 $C_\beta S(v_0^2+v_1^2)$，用极小极大原理即得。

对现在的 $F,G$，(2) 仍成立，(3) 的末项换成 $C S$。故 (4) 以 $c=k$ 和 $\delta=C e^{-a_1 L}$ 成立。设 $L\sqrt{\lambda_2}\ge C_1\log(2+S/q)$，$C_1$ 充分大。由 $\lambda_2\le C$，(5) 中的指数可以换成 $-a_4 L\sqrt{\lambda_2}$。取同一 $m$ 和谱投影 $Q$，则
$$
       |(QF,\phi_m(P)QG)|\le 4^{-2m} W\le k/4 .
$$
(4) 第一式中剔除该谱段后尚有至少 $k/2$，这一段只能对应 $\lambda_1$。再用第二式及 (5)，有
$$
     \frac{k}{2}\lambda_1
        \le L^{-2}\big(\delta+C W e^{-a_4 L\sqrt{\lambda_2}}\big).
$$
因 $k\ge1/2$ 且 $W/k\le4C_0 S/q$，增大 $C_1$ 后即可吸收 $W/k$，得到 (6) 第二个分支。若初设不成立即是第一个分支。

## 全部保留边均为原强度

若希望保持每条已有边的强度均为 $\beta$，可改用[每次只加一个格点](../../../ising-to-o-n/work/center-kernel/passage.md)的路径。设两端各需补至多 $M$ 个格点，按端面逐层补满，每一步中保留所得顶点集的所有最近邻边。若 $q\ge1$，$L\ge C\log(2M)$，则其中有一张自由诱导图，在同一个不变扇区上有
$$
   \boxed{\quad
    \lambda_2\le\frac{C}{L^2}\log^2\!\left(2+\frac{M^2}{q}\right)
       \quad\text{或}\quad
    \lambda_1\le\frac{C}{L^2}\exp[-a L\sqrt{\lambda_2}] .
           \quad}                                                    \tag{8}
$$
特别当 $M=O(L^3)$，这仍给出 $O(L^{-2}\log^2 L)$ 的两谱几何平均上界。顶点集为共同柱加左右的整层延长和各自至多一层未满端面。

事实上，记 $Z_{ij}$ 为左端补 $i$ 点、右端补 $j$ 点的配分。将 $q$ 沿两方向望远镜求和，必有一个小矩形满足
$$
       \log\frac{Z_{ij}Z_{i+1,j+1}}{Z_{i+1,j}Z_{i,j+1}}\ge q/M^2 .
$$
在 $ij$ 图中，记 $y$ 为左端下一个新点，取局部读数
$$
     f(x)=\int \exp\left(\beta u\cdot
                       \sum_{v\sim y,\ v\text{ 已有}} x_v\right)d\sigma(u),
$$
右端同样定义 $g$。两个新点不相邻，因此上式小交比是
$\log[\mu(fg)/(\mu f\cdot\mu g)]$。两测试有固定正上下界，梯度范数有界，于是令 $F=f-\mu f,G=g-\mu g$ 后，
$$
                 k=(F,G)\ge c_\beta q/M^2,\qquad W\le C_\beta .
$$
它们的梯度支撑在两端，公共层距离至少为 $L$。仍有 $\lambda_2\le C$，可取两条相隔两步以上的固定边的内积为试函数，各留一端点后条件方差有一致正下界。将 (6) 的证明中误差 $\delta$ 换成 $C e^{-a_1 L}$，由 $L\ge C\log(2M)$ 可令其至多为 $k/4$。再用 $W/k\le C M^2/q$ 即得 (8)。

(7) 与 (8) 只给单图的必要条件。即便对所有普通长方体都能证明相同的谱下界，也还须处理其中的中间接入强度或未满端面。
