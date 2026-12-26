# 仅有内部流时，取等还需相差一阶的两个中性标量

**研究推导，待复核。** 三维最近邻临界自由 XY 的非高斯共形磁子列，$1<q=2h\le3/2$，假设[内部流系数](../pole/current.md) $B_J>0$。不要求全格距收敛或应力模板非零。写 $y=L_2>q$。

若整数荷的谱底存在一处线性等号，则必有某个 $\beta$ 满足

$$
     \boxed{\quad y\le\beta\le1+h,\qquad
       \beta\in\sigma^{\rm prim}_{2,0},\qquad
       2\beta-1,\ 2\beta\in\sigma^{\rm prim}_{0,0,+} .\quad}         \tag{1}
$$

右侧分别为荷二的标量初级能谱和中性、内部反射偶的标量初级能谱。只须取普通磁点对可见的子空间。若这些带上有限秩，三者都是真正本征值，且相应端矩的原子均非零。故若所有 $\beta\in[y,1+h]$ 都不满足这种组合，就有[全荷严格凸性和各荷谱隙](single.md)的结论。对 $q<3/2$ 且二点正规变化的全格距磁极限，此处的 $q$ 条件自动满足。

## 等半径上不能过平

取第一个等号，使用[单边形式 (2)](single.md#对称短边的读数)的 $b,s,v,A,\tau$，方向坐标为 $(l,c)$，$l=-\log\rho$。由[内部流给出的原子](../pole/atom.md#仅用磁流模板时)及[相邻转移](adjacent.md)可用该组恒等式。写 $a(l)=A(\rho,0)$，$\beta$ 用[对数尺度](ptolemy.md#共同的对数尺度)定义。则
$$
          y\le\beta\le q+1<\min(3,y+1),\qquad
                a(l)=O_*(\rho^\beta),\qquad a(l)>0
$$
在充分小的 $\rho$ 成立。$O_*$ 允许任意固定的正指数损失。

在[核 $K_u$](resonance.md)中令 $|z|=|w|=|u|=1$，先取 $z,w$ 靠近，远离 $u$。等半径的两点 $z,w$ 对应 $c=0$，宽度 $\rho$ 与 $r=|z-w|$ 可比。由 (2) 第一行，$0\le s\lesssim a(l)^2$。故[实色端差](color.md#从两枚重叠到一层的导数)中
$$
     0\le\mathcal N(B_\pm(z)\bar B_\pm(w))
                  \le C_\epsilon r^{2\beta-q-\epsilon}.
$$
其正图费用仍为 $O(r^{-q})$。因 $q\le3/2$，[开迹高次尾](tail.md)允许任意有限 $p>2$。若 $\beta>1+h$，取小 $\epsilon$ 和充分大 $p$，同[一阶导数的传递 (10)](color.md#从两枚重叠到一层的导数)得到
$$
                |\mathcal N(D(z,w)Q(f))|=
                      O_\epsilon(r^{(2\beta-\epsilon)(1-1/p)-q})
                               =o(r^2),
$$
其中 $D$ 是该处跨层插入，$f$ 支在与 $z,w$ 保持正距的小窗。这里可直接对有限个分离标记作球反演换元。为说明对角上的二阶结论，先让 $z,w$ 在同一球上运动，辅助点则在一个三维开片上积分。用解析性，所读核沿该球的二阶导数对一切分离辅助点均为零。这里的球总是以零端为心的球。取两个有限端做正性证明时，对应的球为同一共形图下的像，所需位置可选在[分离开片](buffer.md#多条短边同时居中)内，正的权与坐标变化不影响二阶消失。

固定辅助点 $u$ 为单位向量。让 $z$ 也在单位球上，按与 $u$ 的角距离 $\theta$ 变化。取
$$
             X(\theta)=(f_M,u_0,v,A)
$$
为[一阶形式](curvature.md#取等时的一阶形式)中从 $(z,u)$ 读出的四个量，这里 $u_0=(f_P+f_T)/2$ 以别于点名。在双线性型
$[X,X]=f_M^2-u_0^2+v^2-A^2$
下，核在两单位点上除去 $2G(z,u)G(w,u)$ 就是 $[X(\theta),X(\theta')]$。故上面的二阶条件及对角式给

$$
                [X,X]=0,\qquad [\partial_\theta X,
                                        \partial_\theta X]=0 .      \tag{2}
$$

在 $\theta$ 足够小时 $f_M+u_0>0$。将 $X$ 除以这一和，不改变 (2)。以
$$
             r_\pm=(A\pm v)/(f_M+u_0)
$$
记所得两个坐标，其余有差 $(f_M-u_0)/(f_M+u_0)=r_+r_-$。第二个零式等于 $r_+' r_-'=0$。两者实解析且都在 $\theta\downarrow0$ 时趋零，故有一个恒为零。于是 $s=0$ 且 $v=\pm A$ 在等半径的短边上一致成立。

由于 $s\ge0$，在 $c=0$ 有 $\partial_c s_{\rm o}=0$。代入[一阶形式第二行](single.md#对称短边的读数)，得
$$
                 |\partial_c v_{\rm o}|=d\,a(l)\frac{2\rho}{1+\rho^2}
                                             =o(\rho^2).
$$
但[内部流投影 (6)](curvature.md#唯一两种临界角项)给
$\partial_c v_{\rm o}=-4 B_J\rho^2+o(\rho^2)$，矛盾。遂得 $\beta\le1+h<2$。

## 取等半径上的两个导数

以下函数均限在 $c=0$。写 $b=b_{\rm e},\,s=s_{\rm e},\,v=v_{\rm e}$，撇号为 $\partial_l$，并记
$$
         F=\partial_c v_{\rm o},\quad U=\partial_c b_{\rm o},
                \quad J=\partial_c s_{\rm o},\quad
                       \tau_c=2\rho/(1+\rho^2).
$$
由[三条方程 (2)](single.md#对称短边的读数)，

$$
 \begin{aligned}
              2bs+v^2&=a^2,\\
              bJ+sU+v F&=d\,a^2\tau_c,\\
               b'J+s'U+v' F&=d\,a a'\tau_c .
 \end{aligned}
$$

因此
$$
        (F-vU/b)v'= (d\,\tau_c-U/b)a a'+b'(sU/b-J).                 \tag{3}
$$
这里 $|v|\le a,\ 0\le s\lesssim a^2,\ U=O(\rho^2),\ F\sim-4 B_J\rho^2$。由中性底界 $b=1+O(\rho^y),\ b'=O(\rho^y)$，见[实际跨边换向](single.md#所需的角余项)。故 $J=O(a\rho^2)$，由 (3) 得
$$
         v'=\left(-\frac d{2B_J}+o(1)\right)\rho^{-1}a a'
                                      +O(\rho^y a).
$$
因 $y>\beta-1$，第二项有严格的幂次余量。用[实段插值及最优尺度 (3)](ptolemy.md#共同的对数尺度)，再积分到无穷远，得到
$$
 \begin{aligned}
    v',v&=O_*(\rho^{2\beta-1}),\\
    v'(l_i)&=\left(\frac{d\beta}{2 B_J}+o(1)\right)
                                   \rho_i^{-1} a(l_i)^2,\qquad
                         a(l_i)=\rho_i^{\beta+o(1)} .
 \end{aligned}                                                       \tag{4}
$$
而 $v=o(a)$ 由 (4) 沿该列成立，所以 $s(l_i)\sim a(l_i)^2/2$。

## 两枚标量都须出现

$s$ 在 $c=0$ 的这个首项也确是标量首项。事实上在全部角方向，$v_{\rm e}(l,c)-v(l,0)=O(\rho^3)$，$A(l,c)-a(l)=O(\rho^3)$，$b_{\rm o},v_{\rm o}=O(\rho^2)$。由第一条对角式和正性得 $s_{\rm e},s_{\rm o}=O_*(\rho^{2\beta})$，再作角差有
$$
               s_{\rm e}(l,c)-s(l,0)=
                  O_*(\rho^{\beta+3}+\rho^4+\rho^{2\beta+2}).
$$
每项指数都严格超过 $2\beta$，这里使用 $\beta<2$。角平均不需微分到端点，球谐余项对全部方向一致。

所以 $A$ 的原始荷二标量投影、$v$ 的中性标量投影的 $l$ 导数、$s$ 的中性标量投影，分别以 $\beta,2\beta-1,2\beta$ 为精确指数下端。对 $A$，移去几何因子只差 $O(\rho^{y+2})$；对 $v$，用 $2\beta-1<3$ 排除非标量。这里用到简单的 Laplace 支撑事实。对有指数权后有限变差的实谱测度，变换若为 $O_*(e^{-b l})$，则在 $[0,b)$ 上没有谱权。确实先移走固定 $l_0$，改变量 $x=e^{-E}$ 后看非负整数次矩。其母函数给出 Cauchy 变换在 $|z|>e^{-b}$ 的全纯延拓，实轴反演给结论。若在 $b$ 的某个邻域也没有谱权，则有一个严格指数改进，与最优列下界不合。

荷二的 $\beta<2$ 和中性的 $2\beta-1\le q+1$ 及 $2\beta\le q+2$ 均不能来自标量后裔。标量祖先的非零标量后裔至少加二，且 $y+2>q+2$。非零自旋祖先对该偶磁对只能是偶自旋，降到标量至少再升两阶，不低于五。因此全是初级能谱，得到 (1)。若有局部有限秩，则支持端点的正距间隙迫使各个首项由非零原子给出。
