# 用两个辅助角定量比较任意两枚子窗

**研究推导，待复核。** [两枚正平方](../largefield/boost.md)在极限磁律上把三次比较提高到一次。本页直接在有限图上证明带五分之一次幂误差的一次比较。两个窗可以在看到当前图后任意选择。将两个平方改成两个辅助角，计算相对角度的前三个 Fourier 系数时只需要三组正的实荷源。

## 有限图结论

固定整数 $N\ge2$，零场有限铁磁球面，平方半径任意，磁腿含实际半径。用 $X=\sqrt2s$，$z=(X^1+\mathrm iX^2)/\sqrt2$，
$$
 V(g,k)=\langle z_g\bar z_k\rangle,\qquad
 d(g,k)=V(g,k)^2-\tfrac12\langle z_g^2\bar z_k^2\rangle,\qquad
 d(g)=d(g,g).
$$
给非负窗 $i,u$，$h=V(i,u)>0$，$V(u,u)\le K$，$K\ge1$。读一条归一普通桥 $i\to u$，用 $b$ 表终点，星号表示末图。记
$$
    L(g)=V(i,g)/h,\quad
    M(g,k)=\mathbb E_{iu} V_*(g,k),\quad
    \Delta=V-M,\quad
    A=\Delta(u,u),\quad
    e=\mathbb E_{iu}d_*(u).
$$
此处 $e$ 是误差参数。$A\ge0$，$L(g)=\mathbb E_{iu}(g_b/u_b)$ 于 $0\le g\le u$。

对任意 $0\le g,k\le u$ 有
$$
 \boxed{\begin{aligned}
  \operatorname{Var}_{iu} V_*(g,k)&\le C e,\\
  |\Delta(g,k)-A L(g)L(k)|&\le C_K e^{1/4},\\
  A L(g)L(k)&\le C M(g,k)+C_K e^{1/5}.
 \end{aligned}}                                                     \tag{1}
$$
末行第一项常数可取绝对常数。$A$ 与当前 $u$ 磁窗的[首根参数](../spur/single.md)之差在零与 $\sqrt e$ 之间，后者较大。所有结论不要求 $V(i,u)$ 一致离零。若 $e\ge1$，后两式由 $0\le M(g,k)\le M(u,u)\le V(u,u)$ 即得。

## 一次变终窗及一侧荷源

对两份非负窗 $p,r$ 写
$$
       Z(p,r)=\langle e^{z_p+\bar z_r}\rangle .
$$
在[两荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中沿
$Z(\sqrt{s}\,p,\sqrt{s}\,r)$ 取单变量。它和在正源位置加一枚 $i$ 后以 $\sqrt{s}V(i,r)$ 归一的函数各有非负根参数，按[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)记为 $\lambda_j,\mu_j$。两列相同的指数前因子允许保留。这里要求 $V(i,r)>0$。同窗证明逐字适用，因正负源各沿非负列，未插入式是偶函数，插入式是奇函数。加入的正腿只能接一根 $r$，所以第二式恰为
$\mathbb E_{ir}Z_*(\sqrt{s}\,p,\sqrt{s}\,r)$，见[单腿配对 (4)](../traceaxis/exchange.md#全部负腿取真实终点窗)。

置 $B=\mathbb E_{ir}V_*(p,r)$，$\eta^2=\mathbb E_{ir}d_*(p,r)$。比较前两阶，
$$
 \begin{aligned}
  0\le\sum_j\mu_j^2&=\eta^2-\operatorname{Var}_{ir} V_*(p,r),\\
  \sum_{j\ge2}\lambda_j^2&\le\eta^2,\qquad
     0\le B-(V(p,r)-\lambda_1)\le\eta,\\
    Z(p,r)&=(1+\lambda_1)\exp(B+\xi),
                        \qquad -\eta-\eta^2/2\le\xi\le0 .
 \end{aligned}                                                       \tag{2}
$$
第二行由交错，第三行由 $x-x^2/2\le\log(1+x)\le x$。特别 $B\le V(p,r)$。$d(p,r)$ 在 $p,r\ge0$ 时逐项不减，因固定 $r$ 后是 $p$ 的非负系数二次型，固定 $p$ 亦然，见[同号两列比较](../spur/field.md#一侧荷源)。

给 $0\le g\le u$，在 (2) 中取 $p=r=u+g$。两种终窗 $u+g,u$ 的归一桥权比在 $[1/2,2]$ 内且 $\eta^2\le16 e$，故 $V_*(u+g,u+g)$ 在原 $i\to u$ 律下的方差也至多 $32e$。同理用 $u+g+k,u+k$ 及 $u$，作差得 (1) 首行。因而对于任意实窗 $|g|\le c u,\ |k|\le c' u$，
$$
      \|V_*(g,k)-M(g,k)\|_{L^2(iu)}
                                  \lesssim c c'\sqrt e .            \tag{3}
$$

## 方向的误差

对非负 $g$ 及实窗 $w$，$|w|\le T u$，用[一根空轴的配对二次型](../schur/gram.md#何处确实半正定)，两根起端取 $i,g$，终端同取 $w$。先读从 $i$ 开始的一条并除以 $h$，得
$$
      L(w)\Delta(g,w)\ \ge\
           \mathbb E_{iu}\left[\frac{w_b}{u_b}
                               \{V_*(g,w)-M(g,w)\}\right].
                                                                    \tag{4}
$$
在 $w=u$ 时右端为零，故 $\Delta(g,u)\ge0$。对非负 $p$ 令 $w_0=p-L(p)u$，写 $R(g;k,l)$ 为 (4) 右端将 $w_b$ 换为 $k_b$、第二处 $w$ 换为 $l$ 的双线性型。用 $w=w_0+t u$、任意实 $t$，注意 $R(g;u,l)=0$，对二次式取判别式即得
$$
   |\Delta(g,p)-L(p)\Delta(g,u)|
      \le |R(g;w_0,u)|
             +2\sqrt{\Delta(g,u)|R(g;w_0,w_0)|}.                  \tag{5}
$$
$0\le g,p\le u$ 时由 (3) 右侧为 $O_K(e^{1/4})$（先限 $e\le1$）。再在 (5) 以 $u$ 代 $g$ 得 (1) 第二行。

## 较大正源的配分

设 $A>0$，$m=1/\sqrt A$。考虑任一列
$$
          T\ge 1,\qquad 0\le p,r\le T u,\qquad
          L(p)\asymp L(r)\asymp m,\qquad T^5 e\to0.
$$
这里的比较常数固定，$K^{-1/2}\le m\lesssim T$。则
$$
 \boxed{\quad
       e^{-M(p,r)} Z(p,r)=1+A L(p)L(r)+o(1).
       \quad}                                                       \tag{6}
$$
确实 (2) 中 $\eta^2\lesssim_K T^5 e$，因为按 $r$ 换终窗的密度为 $r_b/(u_b L(r))$，同时 $d_*(p,r)\le T^4 d_*(u)$。该密度有均值一，二阶范数至多 $C_K\sqrt T$。故 (3) 给 $|B-M(p,r)|\lesssim_K T^{5/2}\sqrt e=o(1)$。

现要把 (5) 用到同样的尺度。以 $g=u$ 使用，$w_0$ 的模至多 $T u$，便有
$$
 |\Delta(u,p)-A L(p)|
        \lesssim T\sqrt e + \sqrt A\, T e^{1/4}=o(1/m).
$$
同一估计适用于 $r$。改取 $g=r$ 时，$\Delta(r,u)\lesssim1/m$，并用
$$
     \mathbb E_{iu}(w_{0,b}/u_b)^2
           \le T L(p)\lesssim T m
$$
配合 (3)。
于是 (5) 的右端至多
$$
          C_K\big[T^2\sqrt e+
                   (T^{5/2}\sqrt e/\sqrt m)^{1/2}\big]=o(1).
$$
这就给出 $\Delta(r,p)=A L(r)L(p)+o(1)$。合用 (2) 即证 (6)。

## 两个辅助角

取 $D=A L(g)L(k)>0$，设
$$
   s_1=m/L(g),\quad s_2=m/L(k),\qquad
   p_x=x s_1 g+s_2 k,\quad r_x=x^{-1}s_1 g+s_2 k,\quad
          F(x)=Z(p_x,r_x).
$$
Laurent 展开 $F(x)=\sum_{n\in\mathbb Z} c_n x^n$ 满足
$$
              c_n=c_{-n}\ge0,\qquad c_1^4\le c_0^3 c_2.             \tag{7}
$$
系数由实色配对或条件角图的 Fourier 正性即得。为证后一式，给两份独立均匀辅助角 $\theta_1,\theta_2$，在原图乘权
$$
    \exp\big(2s_1\operatorname{Re}(e^{\mathrm i\theta_1}z_g)
                +2s_2\operatorname{Re}(e^{\mathrm i\theta_2}z_k)\big).
$$
原作用作平面共同旋转不变，故相对角 $\theta_1-\theta_2$ 的密度正比于 $F(e^{\mathrm i(\theta_1-\theta_2)})$。给定所有平面振幅及平面外坐标，取两个辅助角的相反数作新顶点，得到铁磁 XY。其[双角 Gram](../../infrared/sharpness/flow.md#平方恒等式)给辅助点对的一荷四次幂不超过二荷，再用 Jensen 对**加权后**的条件表取平均，得 (7)。

若 (1) 末式失败，对固定 $K$ 先取一列 $e/D^5\to0$。
因 $s_1,s_2\le\sqrt K/D$，在 $x=1,2,4$ 同时用 (6)。归一化
$$
       \widehat F(x)=e^{-s_1^2M(g,g)-s_2^2M(k,k)}F(x)
$$
仍保持 (7)。令 $\gamma=M(g,k)/D$，则
$$
         \widehat F(x)=
             e^{\gamma(x+1/x)}\{3+x+1/x+o(1)\}.
$$
不存在同时使 $\gamma\to0$ 的一列。否则写 $w_n(x)=x^n+x^{-n}-2$，有
$$
    \widehat F(x)-\widehat F(1)
                =\sum_{n\ge1}\widehat c_n w_n(x),\qquad
       \frac{w_n(4)}{w_n(2)}=2^n+2^{-n}+2 .
$$
左端在 $x=2,4$ 的极限分别是 $w_1(2),w_1(4)$。右端的比在 $n=1$ 最小且与其余项有严格间距。故 $\sum_{n\ge2}\widehat c_n w_n(2)\to0$，$\widehat c_1\to1$ 而 $\widehat c_2\to0$，且 $\widehat c_0$ 有界，违反 (7)。

这也说明 $\gamma$ 的正下界可取绝对常数，只需在三个数值 $(3+x+1/x)_{x=1,2,4}$ 的一个绝对邻域中重复最后的估计。固定 $K$ 后令 $e/D^5$ 小于充分小的正常数即可进入该比较，故得 (1) 末式。

## 可后选窗口的尺度

在真实物理前缀上，设原终窗为 $f$，当前活动点为 $i$。下标 $f$ 记按 $i\to f$ 读取，如
$L_f(v)=V(i,v)/V(i,f)$，
$M_f(v,w)=\mathbb E_{if} V_*(v,w)$。用 $a_f$ 表当前图上窗 $f$ 的第一根参数。先在 $f$ 上直接用 (1)，对 $0\le v,w\le f$，
$$
       a_f L_f(v)L_f(w)
            \le C M_f(v,w)+ C_K (\mathbb E_{if} d_*(f))^{1/5}.       \tag{8}
$$
只要求 $V(f,f)\le K$。因此在[真实前缀的单根情形](../spur/single.md)中，$K$ 可取充分大常数，误差同时对全部前缀、所有微观子窗依概率趋零。对前缀处已选定的 $v,w$，(1) 首行和 Doob 还给
$$
       \mathbb E_t\sup_{s\ge t}|M_s(v,w)-M_t(v,w)|^2
                          \le C\mathbb E_t d_*(f),
$$
其中用时间下标标真桥的条件末图预测。

对小窗可再取任意 $s,t>0$ 以及
$$
       u\ge f,\quad s u\ge v,\quad t u\ge w,\quad
       V(u,u)\le K,\qquad
       E=\frac{V(i,u)}{V(i,f)}\,\mathbb E_{iu}d_*(u).
$$
允许 $u$ 在 $f$ 支撑外还有新位置。在支撑内 $E=\mathbb E_{if}[(u_b/f_b)d_*(u)]$，其中 $b$ 是原桥的真实终点。则
$$
 \boxed{\quad
       (a_f-C_K E^{1/4})_+\, L_f(v)L_f(w)
          \le C M_f(v,w)+C_K s t E^{1/5}.
      \quad}                                                        \tag{9}
$$
事实上按 $u$ 用本页原记号，置 $\eta=L(f)>0$，则 $e=\eta E$。按 $f$ 换回的密度为 $f_b/(\eta u_b)$，有均值一、二次范数至多 $\eta^{-1/2}$。因此对 $0\le p,r\le u$，由 (1)
$$
       |M_f(p,r)-M(p,r)|\lesssim\sqrt E,\qquad
       \mathbb E_{if} d_*(f)\le E.
$$
以 $p=r=f$ 代入，结合 (2) 有 $|a_f-A\eta^2|\le C_K E^{1/4}$，只需看 $E\le1$。再对 $v/s,w/t$ 用 (1) 末行，$L=\eta L_f$ 给出 (9)。$E\ge1$ 时可令左侧恒零。

## 一枚微小子窗

还有一个只看原桥后段的版本。设 $V(f,f)\le K$，$a_f\ge\delta>0$，
$0\le v\le f$，记
$$
      x=V(v,v)^{1/2},\quad e_f=\mathbb E_{if} d_*(f),
                          \qquad e_v=\mathbb E_{if} d_*(v).
$$
则有
$$
 \boxed{\quad
    L_f(v)\lesssim_{K,\delta}
        M_f(v,f)+x^{14/15}e_f^{1/15}+x^{2/3}e_v^{1/15}
                            +e_f+e_v^{1/5}.
       \quad}                                                       \tag{10}
$$
这里 $e_v\le e_f$，但保留实际更小的值。为证，取
$s=x+L_f(v)$，零值情形平凡。$u=f+v/s$ 满足 $V(u,u)\le(\sqrt K+1)^2$，$L_f(u)\le2$。在末图上用权 $u_b/f_b$ 乘原后段概率，记这份质量至多二的积分为 $\mathcal I$。令
$$
    \alpha=e_f/s,\qquad \beta=e_v/s^5,\qquad
                     Z=X^1_f,\quad U=X^1_{v/s}
$$
为辅助参数及末图实窗。由 $v_b/f_b\le1$，
$$
   \mathcal I d_*(f)\lesssim_K\alpha,\qquad
   \mathcal I d_*(v/s)\lesssim_K\beta,\qquad
   \mathcal I V_*(u,u)^2\lesssim_K1 .
$$
末式是按 $i\to u$ 的同窗第四矩，用 Jensen 及[一根弱端的全阶上界](../amplitude/tilt.md#一根外腿的高阶相对估计)，不要求 $u$ 本身高斯。

在每份末图考虑 $a=-\operatorname{cum}(Z,Z,Z,U)/6$ 和交换后的 $b'$。同一个弱腿交错给
$$
    0\le a\le\tfrac12 V_*(f,v/s)\sqrt{d_*(f)},
          \qquad \mathcal I a\lesssim_K\sqrt\alpha .
$$
同理 $\mathcal I b'\lesssim_K\sqrt\beta$。用[两组重复磁腿 (1)](../duplicate/third.md)和 Hölder，
$$
 \begin{aligned}
  -\mathcal I\operatorname{cum}(Z,Z,U,U)
   &\le4\sqrt{\mathcal I a\ \mathcal I b'}
      + C (\mathcal I b')^{2/3}
                   (\mathcal I V_*(f,f)^2)^{1/3}\\
   &\lesssim_K (\alpha\beta)^{1/4}+\beta^{1/3}.
 \end{aligned}
$$
展开 $Z+U$ 的四阶累积量，若 $\alpha+\beta\le1$ 则
$E=\mathcal I d_*(u)\lesssim_K(\alpha+\beta)^{1/3}$。
当 $\alpha+\beta$ 足够小，(9) 取 $w=f,t=1$，其左端至少 $\delta L_f(v)/2$，所以
$$
          L_f(v)\lesssim_{K,\delta}
                           M_f(v,f)+s(\alpha+\beta)^{1/15}.
$$
不够小时由 $L_f(v)\le s$ 也成立。末项上控为
$s^{14/15} e_f^{1/15}+s^{2/3} e_v^{1/15}$。代入 $s$ 的定义，按 Young 不等式吸收含 $L_f(v)$ 的部分，得 (10)。

这些估计在小窗上仍有加性误差，尤其不能在任意单点除以 $M_f(v,f)$ 后宣称统一有界。
