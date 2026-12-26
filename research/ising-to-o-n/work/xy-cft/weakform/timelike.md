# 整个类时重数上的大频率极限

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。本页把[标准磁通道](channel.md)的实频率结论放到全部类时谱上。只用[外整锥的图极限和圆周能量](../atlas/detector.md)、[贴边换元](../atlas/cone.md)及通常的谱分解。不用模偏移的矩，也不假定外楔交等于内部截锥。

## 两份重数

在 $p=P_v>0$ 去掉 $p,k=P_y$，用 $\mathcal K$ 表[剩余的重数](../atlas/causal.md#三种半径)，$H_0=(k^2+\mathsf M^2)/(4p),\ Q_0=p(Y^2+R^2)$，$R=\widehat R$。只在输入端限制到 $\mathsf M>0$。由质量与物理伸缩的 Weyl 关系，沿用 $d=\Delta-1/2$，有两套坐标
$$
 \begin{aligned}
    \{\mathsf M>0\}&=L^2(m^{2d-1}dm;\mathcal W),
                  &S_a f(m)&=e^{da} f(e^a m),\\
    \{R>0\}&=L^2(dx;\mathcal V),\quad x=\log R,
                  &S_a h(x)&=h(x-a).
 \end{aligned}
$$
首行的指数只是选定谱密度，并未假设整个类时谱都由一次磁场生成。$\mathcal W$ 中含第一磁分量的一枚固定单位向量。实际伸缩在 $p,k$ 上留下的坐标变换按[贴边换元 (5)](../atlas/cone.md#一个强收敛的换元)取。

先对第一行作一次 Hankel 对合得到 $r^{2d-1}dr$ 坐标，再取 $\log r$ 并乘 $r^d$。把这份径向输入嵌回 $\mathcal K$，对实际正半径投影。所得收缩交织实移，故在对数半径 Fourier 端由可测收缩族
$$
                         U(\tau):\mathcal W\to\mathcal V
$$
给出。此处不对一般输入要求半径谱序，$U$ 不一定有上半平面解析延拓。由[整锥谱坐标](../atlas/spectrum.md#两个切面的归一)，标准投影 $s$、其上的模偏移 $B=B_\infty$ 和全部形状 $F_\infty=F(\sigma_\infty)$ 在这些质量坐标只作用于 $\mathcal W$。确实它们与平移、推进、零向旋转和全伸缩均交换。$\mathcal W_s=s\mathcal W$ 上 $B,F_\infty$ 强交换。设 $F_R=F(\sigma)$ 为[光面形状](../modular/shape.md)的重数乘子，作用于 $\mathcal V$。

## 结论

取
$$
               W_L v=\int_1^2 U(-Lt)t^{iB}v\,dt
                                 \qquad(v\in\mathcal W_s,\ L>0).
$$
这是收缩。对每个 $v\in\mathcal W_s$，每个 $0<a<b<\infty$，有
$$
 \boxed{\begin{gathered}
     \|W_L v\|\to\|v\|,\qquad
       \int_a^b\|U(-Lt)v-W_L t^{-iB}v\|^2\,dt\longrightarrow0,\\
     \|W_{cL}v-W_L c^{-iB}v\|\to0\qquad(c>0),\\
        \|F_R W_L v-W_L F_\infty v\|\to0
                                      \qquad(F\in C(\Sigma)).
 \end{gathered}}                                                      \tag{1}
$$
这给出标准部分的全部角向量，而不只是一枚磁腿上的标量极限。非标准输入 $v\in(1-s)\mathcal W$ 有另一种结论，
$$
          \left\|\int_a^b h(t) U(-Lt)v\,dt\right\|\to0
                                            \qquad(h\in L^1[a,b]). \tag{2}
$$
(2) 不要求实边向量的平方范数平均趋零。另有更精确的半轴式，见 (4)。正频率可用右楔模共轭反射到未来标准部分。

## 先在整条贴边轴保留输入

令
$$
             (\mathcal E f)(x)=
                 (2\pi)^{-1/2}\int_0^\infty e^{-itx}f(t)\,dt .
$$
对任一 $f\in L^2(\mathbb R_+,dt;\mathcal W)$，
$$
  \boxed{\quad
   \lim_{L\to\infty}
       \|\mathbf1_{x>0}\mathcal E[U(-Lt) f(t)]\|^2
      =\|\mathbf1_{x>0}\mathcal E[t^{-iB}s f(t)]\|^2 .
       \quad}                                                       \tag{4}
$$
这一式的关键是不能先把 $\mathcal E f$ 在 $x<0$ 的输入删去，那里的一次谱序对任意类时重数没有根据。

具体地，设 $\xi(p,k,m)$ 取值于 $\mathcal W$。令 $\mathcal R_L=(1+\Delta_L)^{-1}$ 为外截锥图第一槽。沿用[一次换元 (3)–(5)](../atlas/cone.md#一个强收敛的换元)，全取 $\mathcal W$ 值，写
$$
 \begin{aligned}
      f_\xi(p,Y,q)&=2^\Delta p^d\xi(p,2pY,2p q),\\
 H_L^*(l,Y,q)&=L^\Delta H_L(l+L(Y^2+q^2),LY,Lq)\\
       &\longrightarrow
        H^*(l,Y,q)=
          \frac{e^{i\pi\Delta/2}}{\sqrt{2\pi}}
                     \int_0^\infty e^{ilp} f_\xi(p,Y,q)\,dp .
 \end{aligned}
$$
$H_L$ 是该文 (3) 的平移、半轴 Fourier、横向 Fourier 及 Hankel 合成。收敛在 $dl\,dY\,q^{2d-1}dq$ 的平方范数中成立，用简单张量即从该文得到。

同[图补换元](../atlas/cone.md#图补只读一次半径的外侧)，$\langle\xi,(1-\mathcal R_L)\xi\rangle$ 由实际输出的阈值 $R^2\ge Ls'-y^2$ 给出，其中 $s'$ 为对 $p$ 的 Fourier 坐标。此处只需[楔图半轴公式](../coboundary/real.md#压缩实投影)，它不涉及一次半径上盖。阈值非正的平方范数趋零。对正阈值令 $s'=L(Y^2+q^2), y=LY$，输入取 $r=Lq e^{x/L}$，$x$ 遍历全实轴。缩放到共同阈值后，实际输出在 $x>0$ 截断，输入为
$$
    g_L(Y,q,x)=\sqrt2\,q e^{dx/L}
            H_L^*(Lq^2(1-e^{2x/L}),Y,q e^{x/L}).
$$
与该文相同的 Jacobian 给出
$$
        g_L\to g(Y,q,x)=\sqrt2\,q H^*(-2q^2 x,Y,q)
                       \quad\text{于 }L^2(dY\,q^{2d-1}dq\,dx).
$$
确实换元后的原轴条件是 $l>-L(q')^2$，$q'=qe^{x/L}$，趋向整条轴。故变换为收缩，对光滑紧支且 $q'$ 离零的输入用局部收敛和范数收敛即可。实际输出的零半径部分在正阈值时已删去。对数轴的共同伸缩去掉 $\log(Lq)$，将 Fourier 频率乘 $L$；于是极限前的算子为 $U(L\tau)$ 的 Fourier 乘子，随后投影 $x>0$。可以用 $g$ 代 $g_L$，因为算子为收缩。

取 $dY\,q^{2d-1}dq$ 的任一单位标量窗 $a_0$，使
$$
             f_\xi(p,Y,q)=\sqrt2\,q\,a_0(Y,q) f(2q^2p) .
$$
此时 $g=e^{i\pi\Delta/2}a_0(Y,q)\mathcal E f(x)$，恰得 (4) 左侧。另一方面，由[整锥图极限](terminal.md#退化部的弱极限)，图补压于标准部分是
$(1+e^{-2\pi(D-B)})^{-1}s$，$D$ 为物理全伸缩生成元。它在 $f_\xi$ 上只对 $p$ 作 $f(p)\mapsto e^{r/2}f(e^r p)$，此处指 $e^{irD}$ 的作用。固定 $Y,q$ 后换成 $t=2q^2 p$ 不改 $D$。由[半轴 Mellin 计算](../atlas/cone.md#两份测度的比较)，$f\mapsto\mathbf1_{x>0}\mathcal E f$ 的范数平方在 $D$ 谱 $\gamma$ 上的权为 $(1+e^{-2\pi\gamma})^{-1}$，先乘 $t^{-iB}$ 即把 $\gamma$ 换成 $\gamma-B$。所以图极限正是 (4) 右侧。

## 在两块分离的频窗去掉半轴核

极化 (4)，先用 $f,g$ 支在两个有正距离的正紧段。半轴投影的 Fourier 核在这两段上是非零常数乘 $(t-t')^{-1}$，可将 $x>0$ 积分先加 $e^{-\epsilon x}$ 再撤去。因而把第一槽改成 $t f(t)$，再减去第二槽改成 $t' g(t')$ 的原式，核恰被消去。得到
$$
 \lim_{L\to\infty}
   \left\langle\int U(-Lt) f(t)dt,\int U(-Lt')g(t')dt'\right\rangle
     =\left\langle\int t^{-iB}s f(t)dt,
                           \int (t')^{-iB}s g(t')dt'\right\rangle . \tag{5}
$$
对同一紧段上的有界函数，先把两轴切成小区间，只在不相邻区间的矩形上用 (5)。余下矩形的总面积趋零，核消去后的向量范数有一致上界。故极限式对重叠支撑仍成立，再由收缩性延至 $L^1$ 输入。

现在取 $f(t)=\mathbf1_{[1,2]}(t)t^{iB} v$ 得 $\|W_L v\|\to\|v\|$。在任意 $[a,b]$ 上展开 $\int\|U(-Lt)t^{iB}v-W_L v\|^2dt$，第一项至多 $(b-a)\|v\|^2$，另两项均由 (5) 取得极限，故积分趋零。对此断言允许把固定 $v$ 换成随 $t$ 连续的向量，按有限分段常值逼近即可。取 $t^{-iB}v$ 即得 (1) 首行余项。将 $W_{cL}$ 中的 $t$ 换为 $t'/c$ 给 (1) 第二行。(2) 则直接由 (5) 取两槽相同得出。

## 光面形状和无穷远探测器

对 $\xi\in s\mathcal H$ 类时谱，由[光面形状的强收敛](../atlas/spectrum.md#形状随光面强收敛)，
$$
         \|F(\sigma)e^{iL H_0}\xi-e^{iL H_0}F_\infty\xi\|\to0 .
$$
取 $\xi(p,k,m)=a_1(p,k,m)v$，$v\in\mathcal W_s$，$a_1$ 为 $p,m>0$ 内光滑紧支标量。投影实际正半径并转入对数 Fourier 坐标。一次 Hankel 对合将对数质量的 Fourier 变量反号并乘模一相位，这是由两边反向伸缩和酉性得到。于是上式平方至少为
$$
    \int \|F_R U(\tau)v-U(\tau)F_\infty v\|^2
                 |b_L(p,k,-\tau)|^2\frac{dp}{p}\,dk\,d\tau ,
$$
其中
$$
        b_L(p,k,Lt)=\frac1{\sqrt{2\pi}}\int
             e^{iL(e^{2x}/(4p)-tx)}e^{dx}a_1(p,k,e^x)\,dx
$$
已略去横向的公共相位。由[单驻点计算](../coboundary/mellin.md#只剩一个驻点)，
$$
         L|b_L(p,k,Lt)|^2=
              \frac{(2pt)^d}{2t}|a_1(p,k,\sqrt{2pt})|^2+o(1)
$$
在所选 $p,k$ 及任意正紧 $t$ 段一致。可取 $a_1$ 使主项在一份固定正测度的 $p,k$ 盒和 $a\le t\le b$ 上有共同正下界。故
$$
     \int_a^b\|F_R U(-Lt)v-U(-Lt)F_\infty v\|^2dt\to0 .
$$
仍可取连续的 $v(t)=t^{iB}v$。由于 $F_\infty$ 与 $B$ 交换，在 $[1,2]$ 积分给出 (1) 最后一行。
