# 格点磁二点的定量空间旋转

**研究推导，待复核。** 三维最近邻 $O(N)$，任意固定有限 $N\ge2$。取零场偶周期立方盒的极限，假定 $m_*=0$。写
$$
          G(x)=\langle s_0\cdot s_x\rangle,\qquad g(n)=G(ne_1).
$$
用第一坐标作时间，取过零点面的反射空间中单点自旋的谱测度，对各分量求和。以 $e^{-E}$ 表示单步正转移的谱值，轴向连续插值 $g(r)$ 用同一份谱测度积分 $e^{-rE}$，$r>0$。$E=+\infty$ 的部分不贡献。

## 结论

对 $R=|x|_2\ge2$ 一致有
$$
    \boxed{\qquad
       |G(x)-g(R)|\le C R^{-5/2}\log^7(2R).
    \qquad}                                                        \tag{1}
$$
若 $\beta\in\mathcal D_N$，则 $g(R)\ge cR^{-2}$，因此相对误差也趋于零，并有严格幂次。这里比较的是**同一份格点态**的所有方向，轴向轮廓可随半径变化。

更一般地，考虑坐标及过格点面对角反射正、平移与立方群不变的格点概率。令 $G$ 为有界实单点标量的自配对，或有限个这样的自配对之和。假设
$$
                g(n)\le C n^{-q}\qquad(n\ge1),\quad 0\le q<4 .
$$
则
$$
       |G(x)-g(R)|\le C_q R^{-2-q/2}\log^{9(4-q)/4}(2R).             \tag{2}
$$
对原模型，零磁化时的平移混合和[块最大相关 (1)](../../../ising-to-o-n/work/continuity/maximal.md)给 $q=1$。[切面下界](../../../ising-to-o-n/work/periodic-threshold/chord.md)适用于二点不可和的情形，轴向插值用不增性即可。这里对非平移不变 Gibbs 态不作同样的空间旋转断言。

[Qiu 定理 1.2–1.3](https://arxiv.org/pdf/2612.26587v1#page=4)讨论归一化极限及空间旋转，定理 1.2(ii) 的固定外自旋还要求同向。下面采用其复转角的想法，直接在有限格距用不同法向的转移谱。保留格点[能量下界 (1)](../erosion/cone.md)，使实轴上很小的误差可以传到虚角高度接近 $\frac12\log R$。

## 两个法向的解析表示

先固定第三坐标 $w\in\mathbb Z$，在前两个坐标内用半径 $r$，以 $r$ 充分大为准，估计不依赖 $w$。联合谱公式为
$$
 G(n,m,w)=\int e^{-nE+\mathrm i p m+\mathrm i p' w}
                         \,d\mu(E,p,p')\qquad(n\ge1).
$$
$\mu$ 是有限正测度，在两个切向动量上分别反号不变。由[整个转移空间的谱锥](../erosion/cone.md#回到任意转移向量)，$|p|\le E+C E^3$ 在小 $E$ 上成立。这里一次项的系数一是必要的。

取小常数 $\kappa>0$，对 $u\ge0$ 定义整函数
$$
 \begin{aligned}
   F_u(z)&=\int_{E\le\kappa e^{-u}}
            \exp[-r E\cos z+\mathrm i r p\sin z+\mathrm i p' w]\,d\mu,\\
   D_u(z)&=F_u(z)-F_u(\pi/2-z).
 \end{aligned}                                                       \tag{3}
$$
第二个 $F_u$ 是改用第二坐标作时间所得。设 $z=x+\mathrm i y$，$|x|\le\pi/2$，$|y|\le u$，则实部指数至多
$$
     -r\cos x\,(E\cosh y-|p|\sinh|y|)
                     \le -\tfrac12 r E\cos x\,e^{-|y|}.
                                                                    \tag{4}
$$
确实 $E^2 e^{2|y|}\le\kappa^2$。因此 $F_u$ 在所述矩形上一致有界。若 $|x|\le\pi/4$ 且 $r e^{-|y|}\ge1$，则
$$
      |F_u(z)|\le C (r e^{-|y|})^{-q} ,
                                                                    \tag{5}
$$
取上式实指数的轴向谱积分并用 $g$ 不增即可。另一方面，$x\in[\delta,\pi/2-\delta]$、$|y|\le u\le v$、$0<\delta\le1/4$ 时，
$$
       |D_v(z)-D_u(z)|
                \le C \exp[-c r\delta\,e^{-|y|-v}].                 \tag{6}
$$
因为只需计 $E>\kappa e^{-v}$ 的部分。

## 实轴上两种插值相合

取
$$
   l=\log r,\qquad \delta=1/l,\qquad T=\tfrac14\log l,\qquad
              I=[\delta,\pi/2-\delta].
$$
先证
$$
            \sup_{x\in I}|D_{2T}(x)|\le C\exp[-c r l^{-3/2}].
                                                                    \tag{7}
$$
将两个表示的差先视为实坐标 $a=r\cos x,\ b=r\sin x$ 上的函数，保持谱截断不变。若 $a,b$ 为整数且都至少 $r\delta/4$，未截断值由立方对称相同，去掉的两条尾共至多 $C\exp[-c r\delta e^{-2T}]$。任意实 $a,b\ge0$ 处，沿每个坐标的 $k$ 阶导数至多 $C(2\kappa e^{-2T})^k$，直接微分两个截断积分即可。

对 $a,b$ 分别用从其整数部分开始的 $k$ 个连续整数作插值，$k=\lfloor c_1 r l^{-3/2}\rfloor$。单变量 Lagrange 插值权绝对和至多 $C_0^k$，因为每一权的分母为 $j!(k-1-j)!$，分子至多 $(k-1)!$ 的固定倍数。余项由 $k$ 阶导数上界乘 $k!$ 再除 $k!$ 控制，对复值函数可分别取实虚部。两次插值使截断尾最多多付 $C_0^{2k}$，导数误差至多 $C(1+C_0^k)(2\kappa e^{-2T})^k$。先取 $c_1$ 足够小，再令 $r$ 充分大，便得 (7)。所用整数点均满足刚才的最小坐标要求。

## 随高度移动谱截断

令
$$
    m=\left\lfloor\frac{l/2-2\log l}{T}\right\rfloor,\qquad Y=mT .
$$
下面说明在 $x=\pi/4$ 附近一个固定实宽度内，$|y|\le Y$ 有
$$
              |D_{Y+T}(x+\mathrm i y)|\le C\exp(-c l^2).
                                                                    \tag{8}
$$
若从实轴起就只用最后的谱截断，(7) 的指数会变差。为此每次增加高度 $T$ 时，才将允许的能量上限乘 $e^{-T}$。

写 $\lambda=\pi/|I|=2+O(l^{-1})$，$\varphi(x)=\sin(\lambda(x-\delta))$。取 $a_0=c_2 r l^{-2}$，$c_2$ 充分小，递推
$$
       a_{j+1}=a_j\,\frac{\sinh(\lambda T)}{\sinh(2\lambda T)} .
$$
对 $0\le j\le m$ 有
$$
                 a_j\asymp c_2 r l^{-2} e^{-2jT} .                 \tag{9}
$$
确实每步因子为 $e^{-\lambda T}/(1+e^{-2\lambda T})$，$e^{-2\lambda T}\le l^{-1}$，且 $mT\le l/2$。特别 $a_m\ge c l^2$。

由 (7) 起步，在 $0\le j<m$ 上归纳
$$
      |D_{(j+2)T}(x+\mathrm i jT)|
                 \le C_1(j+1)\exp[-a_j\varphi(x)]\quad(x\in I).
$$
把 $\log|D_{(j+2)T}|$ 放在矩形 $x\in I,\ jT\le y\le(j+2)T$ 内。由 (4)，其余三条边上 $|D_{(j+2)T}|\le C_1$。对数的次调和性给出
$$
   |D_{(j+2)T}(x+\mathrm i y)|
       \le C_1(j+1)\exp\left[
             -a_j\varphi(x)\frac{\sinh(\lambda((j+2)T-y))}
                                      {\sinh(2\lambda T)}\right].
$$
到 $(j+1)T$ 的水平边就得到 $a_{j+1}$。若再把截断改为 $(j+3)T$，由 (6) 在这条边付
$$
                 C\exp[-c r l^{-1}e^{-(2j+4)T}]
                  = C\exp[-c r l^{-2}e^{-2jT}].
$$
这可由 $C_1\exp[-a_{j+1}\varphi(x)]$ 支付，故归纳成立。对矩形的下半高度区间 $[jT,(j+1)T]$，上式中乘 $\varphi$ 的量始终至少为 $a_{j+1}$。在此区间直接换成最终截断 $Y+T$，由 (6) 至多付 $C\exp[-c r l^{-1}e^{-2Y-T}]$，也为 $O(\exp(-c' l^2))$。$x$ 取 $\pi/4$ 附近时 $\varphi$ 一致离零。负高度同理，得 (8)。

## 只余常数谐波

实角上取 $F=F_{Y+T}$ 在 $[-\pi/4,\pi/4]$ 的限制，再以 $\pi/2$ 为周期延拓。因为 $F$ 为偶函数，实轴上接缝处连续。对非零频率 $k\in4\mathbb Z$，将系数积分沿矩形移到高度 $-\operatorname{sgn}(k)Y$。由 (5)，水平边贡献至多
$$
                        C r^{-q}e^{-(|k|-q)Y}.
$$
两个竖边合在一起只需估计
$F(\pi/4+\mathrm i y)-F(-\pi/4+\mathrm i y)=D_{Y+T}(\pi/4+\mathrm i y)$。
由 (8)，其模至多 $C e^{-c l^2}\min(1,|y|)$。原点附近的 $|y|$ 因子来自差值在零高度消失和邻近小圆上的 Cauchy 估计。因此竖边至多贡献 $C e^{-c l^2}|k|^{-2}$。对全部非零谐波求和，实角上任意两处之差至多
$$
                   C r^{-q}e^{-(4-q)Y}+C e^{-c l^2}
             \le C r^{-2-q/2}(\log r)^{9(4-q)/4}.                  \tag{10}
$$
最后用了 $Y\ge l/2-(9/4)\log l$。实轴上在每一片改回未截断谱积分的误差至多 $C\exp[-c r e^{-Y-T}]$，远小于 (10)。

给定格点 $x$，先把绝对值最大的坐标移到首位并取各坐标非负。对第一、第二坐标用 (10)，平面半径至少 $R/\sqrt3$，第三坐标为固定整数。可将前两坐标换为平面半径和零，首坐标按实时间谱插值。再对第一、第三坐标用 (10)，此时未动的坐标为零，起点和终点都用同一第一轴的实时间谱插值。即得到 (2)，继而得 (1)。
