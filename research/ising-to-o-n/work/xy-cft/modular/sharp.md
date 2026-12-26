# 全格正转移的低能轴向谱锥常数一

**研究推导，待复核。** 在[直轴及面对角的全格表示](tilt.md)上工作。三维各向同性零场最近邻铁磁 XY 或 Ising 的自由态皆适用。不用磁场标度律、压强余项或临界点的特殊性质。结论是对**整个**反射空间的谱投影成立。

## 结论

在任一坐标二平面，令 $e,f$ 是一对格轴，或同时旋转 $45^\circ$ 后的一对方向，以 $e$ 作欧氏时间。$H_e,P_f$ 都用格步长度作单位，即面对角的一步长度为 $\sqrt2$。对任意 $\sigma>0$ 有 $b_\sigma>0$ 使联合谱满足
$$
       \boxed{\qquad E\le b_\sigma\quad\Longrightarrow\quad
                           |p|\le(1+\sigma)E .\qquad}                 \tag{1}
$$
两方向均按上述相同单位取 $E,p$。因而在格距趋零时，任意有限物理能量带的超积闭包内由真实平移给出的生成元满足 $|P_f|\le H_e$。在三维的轴向时间表示中，此处得到的是**每条**空间格轴上的式子，并未直接断言两维动量的欧氏模长界。

## 一步改进的几何

设已在 $E\le b$ 上对所有这些方向取得 $|p|\le CE$，$C>1$。起步可用[粗谱锥](tilt.md#两类反射空间)。写
$$
    \epsilon=\frac{C-1}{C+1},\quad
    u=t+ix,\quad v=t-ix,\quad w=u-\epsilon v .
$$
[低能函数 (2)](tilt.md#低能函数) 的有界管域 $D$ 可写成
$$
               \operatorname{Re}w>0,\qquad
               (1-\epsilon^2)\operatorname{Re}v>
                                      \epsilon\operatorname{Re}w .
$$
另一组轴按 $\alpha=\pi/4$ 旋转，坐标为 $u'=e^{-i\alpha}u,\ v'=e^{i\alpha}v$，有界管域记为 $D'$。在 $w=0,\ v=1$ 这两个管域都没有正余量。但在 $w=0$ 沿复切向 $v$ 移动，有
$$
 \begin{aligned}
 \operatorname{Re}(u'-\epsilon v')
   &= \operatorname{Re}(e^{-i\alpha}w)
                       +2\epsilon\sin\alpha\,\operatorname{Im}v ,\\
 \operatorname{Re}(v'-\epsilon u')
   &= (1-\epsilon^2)\cos\alpha\,\operatorname{Re}v
          -(1+\epsilon^2)\sin\alpha\,\operatorname{Im}v
                       -\epsilon\operatorname{Re}(e^{-i\alpha}w) .
 \end{aligned}                                                       \tag{2}
$$
故可设
$$
             \rho=(1-\epsilon^2)/32,\qquad d=\epsilon\rho/16.
$$
于是下面的三件事同时成立。

* $|v-1|\le\rho,\ |w-d|<d$ 时在 $D$ 内。
* 在圆弧 $J=\{|v-1|=\rho,\ \operatorname{Im}v\ge\rho/2\}$ 上，$|w-d|\le2d$ 全在 $D'$ 内。
* 在 $J$ 上，$|w-d|\le d/2$ 在 $D\cap D'$ 的紧子集内。

这些不等式直接代入 (2) 即得。$J$ 占整圆三分之一。

## 有限阶 Taylor 估计

在方向 $e$ 的非负半空间取任意有界局部函数 $F$。用 $L_0=\overline{\theta_e F}, R_0=F$，故沿 $e$ 定义低能函数可取 $j_0=0$。以同一位置函数定义另一方向的低能函数。写
$$
       F_N(w,v)=\sum_{k\ge0} a_{k,N}(v)(w-d)^k
$$
表示前者在新坐标中的 Taylor 展开。两函数的正常界都记为 $C_F$，允许改变该记号。$|v-1|\le\rho$ 时有
$$
                   |a_{k,N}(v)|\le C_F d^{-k} .
$$
对 $v\in J$，从另一方向半径 $2d$ 的估计以及半径 $d/2$ 上的[交域指数相合](tilt.md#交域估计)得
$$
       |a_{k,N}(v)|\le C_F\left((2d)^{-k}
                             + e^{-\gamma N}(d/2)^{-k}\right) .
$$
取 $0<\kappa<\gamma/\log4$。指数率与 $\kappa$ 只依赖 $b,C$，不依赖 $F$。于是对 $k\le\kappa N$，在 $J$ 上可用 $2C_F(2d)^{-k}$。对 $v\mapsto\log|a_{k,N}(v)|$ 在圆心应用次平均不等式，得
$$
            |a_{k,N}(1)|\le 2C_F(2^{1/3}d)^{-k},
                       \qquad 0\le k\le\kappa N .                     \tag{3}
$$
只估计到与 $N$ 成正比的阶数。两份含截止的全纯函数并不要求在复交域完全相等。

## 偶系数与正谱

在 $v=1,w=d$，联合谱表达的权为
$$
    \exp\!\left(-\frac{N}{2}\big[(\epsilon+d)(E-p)+(E+p)\big]\right).
$$
因为 $t=(u+v)/2$，$ix=(u-v)/2$，这就是 $\exp(-NtE+iNxp)$。$F$ 作两端相同的反射向量，故 $a_{2j,N}(1)$ 是对此正权乘以
$$
                    \frac{[N(E-p)/2]^{2j}}{(2j)!}
$$
按 $\nu_F$ 在 $E\le b$ 上积分，逐项非负。取 $r=2^{1/6}d$。由 (3)，
$$
        \sum_{0\le2j\le\kappa N} a_{2j,N}(1) r^{2j}
                                       \le C'_F                         \tag{4}
$$
与 $N$ 无关。取 $0<b'\le b$ 足够小，使 $E\le b'$ 时 $r|E-p|/2\le\kappa/8$。若 $|z|\le\kappa N/8$ 则
$$
         \sum_{0\le2j\le\kappa N}\frac{z^{2j}}{(2j)!}
                                   \ge \tfrac14 e^{|z|}
                \qquad(z\in\mathbb R).
$$
确实，全偶级数至少为 $e^{|z|}/2$，去掉的尾至多为 $e^{|z|}$ 乘均值 $|z|$ 的 Poisson 变量超过 $\kappa N$ 的概率。于是 (4) 控制
$$
 \int_{E\le b'}
   \exp\!\left(-\frac N2\big[\epsilon'(E-p)+(E+p)\big]\right)
                       \,d\nu_F\le4 C'_F,\qquad
             \epsilon'=\epsilon-(2^{1/6}-1)d .                       \tag{5}
$$
这里用了 $|E-p|\ge E-p$。令 $N\to\infty$，可知该区域内 $\epsilon'(E-p)+(E+p)\ge0$ 几乎处处。$F$ 的稠密性使所排除的谱投影为零。再反转 $f$ 得另一个符号，故
$$
             |p|\le \frac{1+\epsilon'}{1-\epsilon'}E
                            \qquad(E\le b').
$$
同时对直轴和面对角作此改进。每次输入只有两者共用的前一轮常数。由 $\rho=(1-\epsilon^2)/32$，迭代中 $\rho$ 有正下界，而 $\epsilon$ 至少按一个固定比例下降。对任意给定的 $\sigma>0$ 只需有限次步骤，每次保留某个正的能量截止，即证 (1)。

## 物理能量

对格距 $a$ 用 $H_{e,a}=H_e/a,\ P_{f,a}=P_f/a$。固定物理上限 $L$，最终 $aL\le b_\sigma$，所以在该带上 $|P_{f,a}|\le(1+\sigma)H_{e,a}$，所有指数和连续谱函数均可在固定紧集上取超积。令 $\sigma\downarrow0$，再令 $L\uparrow\infty$ 即得所述极限谱锥。保留物理热隙 $h>0$ 时，高于任意固定物理能带的尾在实位移处还至多为 $e^{-hL}$。因此有正热隙的实平移在极限中向 $|\operatorname{Im}x|<h$ 的延拓只用极限谱锥。若需要格点上一致的复域，可先取 $|\operatorname{Im}x|\le h'<h$，再按 $(1+\sigma)h'<h$ 选择低能截止，去掉该截止以上部分的**实轴**误差至多为 $e^{-h b_\sigma/a}$。未宣称这个高能尾本身有同宽复延拓。
