# 两端角权的拆分与单环的常斜率

## 积分不等式

取 $N\ge3$，$\tau=N-1$，$x=1+t$。两份独立球面方向的内积 $t$ 的律在新变量上正比于
$[x(2-x)]^{\tau/2-1}\,dx$。给定正的两端有效角权 $K_A(x),K_B(x)$，都按 $x=1+t$ 记自变量。分别可来自任意有限的零场单位球面铁磁网络。假设其中至少一张图的两端由正强度路径连通。设
$$
 \begin{gathered}
    d\nu=\mathrm{const}\cdot [x(2-x)]^{\tau/2-1}K_A(x)K_B(x)\,dx,\qquad
    m=\mathbb E_\nu x,\qquad d\rho=x\,d\nu/m,\qquad
                 L=\frac{m(\tau+2)}{\tau+m},\\
     Q(f,h)=\mathbb E_\rho[(m-x)fh]+(L-m)\mathbb E_\rho f\,\mathbb E_\rho h,\\
     f_A=(2-x)(\log K_A)',\qquad f_B=(2-x)(\log K_B)' .
 \end{gathered}
$$
所有积分均在 $[0,2]$ 上，$\nu,\rho$ 都是概率。

**定理。** $Q(1,1)>0$，且
$$
   \boxed{\quad
   D(f_A,f_B):=\frac{Q(1,f_A)Q(1,f_B)}{Q(1,1)}-Q(f_A,f_B)\ \ge0 .
   \quad}                                                             \tag{1}
$$
两端权都非恒定时严格。这个结论控制[单环增广矩阵](cycle-force.md)中两条弧斜率各自为常数的整个子空间。

事实上 $g=m-1\in(0,1)$ 是两端图并联时的点积均值。由[二次球谐上界](../../longitudinal-zero/terminal.md)，
$\operatorname{Var}_\nu x\le (1-g^2)/N$，所以
$$
  Q(1,1)=L-\mathbb E_\rho x
    =\frac{m(2-m)}{\tau+m}-\frac{\operatorname{Var}_\nu x}{m}
    \ge(2-m)\left(\frac m{\tau+m}-\frac1{\tau+1}\right)>0 .
$$
以下 $D(f,h)$ 用 (1) 的定义双线性延拓，特别地 $D(1,h)=0$。


## 总导数的恒等式

记 $F=f_A+f_B$。对光滑实函数 $f$，有
$$
 \boxed{\quad
      D(f,F)=-\frac1m\operatorname{Cov}_\nu
                            (x,\tau f+x(2-x)f') .
       \quad}                                                         \tag{2}
$$
为证，在 $\rho$ 上分部积分得到
$$
      \mathbb E_\rho[F f]
        =\mathbb E_\rho\left[
             \tau(1-1/x)f-(2-x)f'\right] .
$$
乘入 $2-x$ 后两端的边界项均为零。代入 $f=1,x$，
$$
      \mathbb E_\rho F=\tau(1-1/m),\qquad
      \mathbb E_\rho[xF]=(\tau+1)\mathbb E_\rho x-(\tau+2).
$$
因此 $Q(1,F)=(\tau+1)Q(1,1)$。在
$D(f,F)=(\tau+1)Q(1,f)-Q(f,F)$ 中再对 $f,xf$ 用同一分部恒等式，整理为
$$
   -\mathbb E_\rho[(x-m)(\tau f/x+(2-x)f')] ,
$$
即 (2)。

对 $r>0$ 定义
$$
      h_r(x)=\frac{2-x}{x+r} .
$$
此时
$$
             \tau h_r+x(2-x)h_r'
          = h_r\left(\tau-\frac{(2+r)x}{x+r}\right)
          =(\tau-2)h_r+r h_r^2 .
$$
右侧在 $(0,2)$ 严格递减，故 $D(h_r,F)>0$。将 $h_r$ 乘以 $2+r$ 再取 $r\to\infty$，极限 $2-x$ 也有同一严格结论。此处用到 $\tau\ge2$。

## 单极比较

设 $c_f=-\operatorname{Cov}_\rho(x,f)$。对于 $h_r$ 它严格为正。归一化的核
$$
        B(r,s)=\frac{D(h_r,h_s)}{c_{h_r}c_{h_s}}
$$
对 $r,s>0$ 各自不减。此步只用 $Q(1,1)>0$。

事实上加常数和乘正常数不改变该比，故可把 $h_r,h_s$ 分别换成
$u=1/(x+r),v=1/(x+s)$。在 $D$ 中再把两个函数都减去其 $\rho$ 均值。用 $(x-m)u=1-(m+r)u$，得
$$
      B(r,s)=\frac1{Q(1,1)}+\frac{\mathbb E_\rho u}{c_u}
            -(m+r)\frac{\operatorname{Cov}_\rho(u,v)}{c_u c_v}.
$$
固定 $r$。由双份协方差公式，
$\operatorname{Cov}_\rho(u,v)/c_v$ 正是 $[(x+r)(y+r)]^{-1}$ 在下述概率下的均值，
$$
   \mathrm{const}\cdot \mathbf 1_{x>y}
         \frac{(x-y)^2}{(x+s)(y+s)}\,d\rho(x)\,d\rho(y).
$$
它随 $s$ 不增。因为 $x>y$ 的指示乘 $(x-y)^2$ 的保序二阶子式非负，在正区域可直接用
$\partial_x\partial_y\log(x-y)^2=2/(x-y)^2$，交叉项为零时显然。故两坐标正关联，且任意两个同向逐坐标单调的读数也正关联。后者也可先固定一个坐标取条件协方差，再用另一坐标的条件律随所固定的坐标随机增大。将 $s$ 增至 $s'>s$ 时的重权因子
$(x+s)(y+s)/[(x+s')(y+s')]$ 逐坐标递增，被平均的读数则递减。这就证明了所述单调性。


## 拆分

任一角权恒定时 (1) 取等号。现在设两者都非恒定。由[外端角权的实根逼近](shift.md#外端角权)，取两个非恒定多项式序列，在复紧集上一致逼近两个角权，根为 $-r$，$r>0$。这些 $r$ 有共同的正下界 $\epsilon$，因为两个角权在零点都不为零。可以略过有限多个开头项。直接边的指数因子也可单独用远负根逼近。

于是 $f_A,f_B$ 分别由有限个 $h_r$ 的和 $f_{A,n},f_{B,n}$ 一致逼近。全程固定原来的概率 $\rho$ 和原来的 $D$。记 $r_n$ 为两和中全部参数的最小者。由 $B$ 的单调性，
$$
 \begin{aligned}
       D(f_{A,n},f_{B,n})&\ge c_{f_{A,n}}\,
                  \frac{D(h_{r_n},f_{B,n})}{c_{h_{r_n}}},\\
       D(f_{A,n},f_{B,n})&\ge c_{f_{B,n}}\,
                  \frac{D(f_{A,n},h_{r_n})}{c_{h_{r_n}}}.
 \end{aligned}
$$
分别除以右边最前面的正因子，再相加，得到
$$
 \left(\frac1{c_{f_{A,n}}}+\frac1{c_{f_{B,n}}}\right)
                D(f_{A,n},f_{B,n})
       \ge\frac{D(h_{r_n},f_{A,n}+f_{B,n})}{c_{h_{r_n}}}.
$$
取子列使 $r_n$ 在 $[\epsilon,\infty]$ 内收敛。右侧可把 $h_{r_n}$ 换成 $(2+r_n)h_{r_n}$，于是极限由 (2) 严格为正。左侧 $c_{f_A},c_{f_B}>0$，因为两份角权的对数导数均为正且不增。故 (1) 严格成立。

## 常斜率

回到[单环的零方向](cycle-force.md#零方向)。只看 $s=+1$。在该文 (6) 的左侧取
$$
         X_\ell=z+a Q^A(h_\ell),\qquad
         Y_\ell=-b Q^B(h_\ell),\qquad  z,a,b\in\mathbb R .
$$
即两侧斜率各自为常数 $a,b$，端点常数差为 $z$。称得到的二次型为 $M(z,a,b)$。此处 $a,b$ 是测试系数。$K_A,K_B$ 取两条弧的实际角权。

**结论。** 有
$$
                  \inf_z M(z,a,b)=m D(f_A,f_B)(a-b)^2 .             \tag{3}
$$
因此常斜率情形成立。一般单环上还需处理随次数改变的斜率。

事实上令 $e_0,e_A,e_B$ 为三个坐标向量。下面的三个混合恒等式足够，
$$
 \begin{aligned}
  M(e_0,e_0)&=mQ(1,1),\\
  M(e_0,e_A)&=mQ(1,\tau/2-f_A),\\
  M(e_A,e_B)&=mQ(\tau/2-f_A,\tau/2-f_B),
 \end{aligned}                                                       \tag{4}
$$
另有交换 $A,B$ 的版本。用 $M(v,w)$ 表示极化所得的双线性型。因为 $e_0+e_A+e_B$ 是零方向，消去 $e_0$ 后剩余矩阵的两行和都为零。其交叉项由 (4) 是 $-m D(f_A,f_B)$，证明 (3)。


## 混合项的计算

用球面热半群 $e^{\delta\Delta_{\mathbb S}/2}$，在两条弧各自的两个端点内侧插入时长 $\delta>0$ 的小段。即原来端点的方向在各弧内先通过这样的热核，再进入原弧。记新端点为 $p,q$，各弧内另有 $p_A,q_A,p_B,q_B$。取读数
$$
    V_0=(s_p+s_q)/\sqrt2,\qquad
    V_A=\frac{V_0-(s_{p_A}+s_{q_A})/\sqrt2}{\delta},
$$
$V_B$ 同理。给定 $s_p=e,s_q=f$，两侧独立。由热半群的一阶展开，
$$
      \mathbb E[s_{p_A}\mid e,f]
          = e+\delta\left[-\frac{\tau}2 e
               +(\log K_A)'(x)(f-(e\cdot f)e)\right]+O(\delta^2).
$$
确实对 $e K_A(x)$ 和 $K_A(x)$ 分别施加两端的热半群并取比，分部来自乘积公式
$\Delta_{\mathbb S} e=-\tau e$ 和球面梯度的混合项。球面紧且 $K_A$ 正、光滑，余项一致。加上另一端的展开，得
$\mathbb E[V_A\mid e,f]\to(\tau/2-f_A)V_0$。同样处理 $B$。由于 $|V_0|^2=x$，且这些条件均值都与 $e-f$ 正交，在[增广二次型 (1)](cycle-matrix.md#端点修正)中取相应混合项并令 $\delta\downarrow0$，所得正是 (4) 的右侧。

再按[单环球谐分解](cycle-matrix.md#余下的端点矩阵)计算同一混合项。该文 (8) 是球谐恒等式，适用于上述热核小段。其第 $\ell$ 个相邻球谐商为 $e^{-h_\ell\delta/2}$。$V_0$ 的和通道端点读数差为一，差通道为零。将 $V_A$ 只放在 $A$ 弧上。设原弧第 $\ell$ 个相邻球谐商为 $a_\ell$，则它在和通道的读数为
$$
     X_\ell=\frac1\delta
         \left(1-\frac{(1+a_\ell)e^{-h_\ell\delta/2}}
                              {1+a_\ell e^{-h_\ell\delta}}\right)
                   \ \longrightarrow\
              \frac{h_\ell}{2}\frac{1-a_\ell}{1+a_\ell}=Q^A(h_\ell).
$$
差通道为零。$V_B$ 的同类读数按负号约定趋于 $-Q^B(h_\ell)$。这些读数由 $O(h_\ell)$ 一致控制，球谐级数因原弧的快速衰减可逐项取极限。内弧条件协方差项在 (4) 所列的混合配对中都为零，因为两弧分别支撑或有一列仅在端点。同样，[零方向配方 (6)](cycle-force.md#零方向)中添加的一阶差商平方在这些混合配对中也都为零。因此这次计算给出 (4) 左侧。这里没有对同侧 $V_A$ 的平方取小段极限。


## 任意多份的拆分

(1) 还可加强。取任意有限多份角权 $K_i$，以其乘积定义以上 $\nu,\rho$，至少有一份非恒定。令 $f_i=(2-x)(\log K_i)'$。对任意实数 $z_i$，
$$
                \sum_{i,j} D(f_i,f_j)(z_i-z_j)^2\ge0 .              \tag{5}
$$
特别地可把所有单个根都当成单独一份。该结论无需各个 $D(f_i,f_j)$ 逐项非负。

先考虑有限多个单根，或在前面实根逼近中取充分靠后的近似。用 $\alpha,\beta$ 标记单根，$c_\alpha=c_{h_{r_\alpha}}$，$r_*$ 为最小参数，$b_\alpha=B(r_\alpha,r_*)$。由 (2) 及上述取极限论证，
$$
               \sum_\alpha c_\alpha b_\alpha>0 .
$$
事实上此和为把所有近似单根函数之和与最小根函数代入 $D$ 后，除以最小根函数的 $c$。任一收敛子列对应的极限严格为正。单调性给出
$$
             B(r_\alpha,r_\beta)\ge\max(b_\alpha,b_\beta).
$$
故只需证明右侧作为权时 (5) 成立，每个指标再有质量 $c_\alpha$。

令 $z_\alpha$ 减去共同常数，使 $\sum c_\alpha z_\alpha=0$。核
$M_{\alpha\beta}=\max(b_\alpha,b_\beta)$ 的每个加权行和都严格正。又
$$
          \sum c_\alpha c_\beta z_\alpha z_\beta M_{\alpha\beta}\le0 .
$$
确实用 $2M_{\alpha\beta}=b_\alpha+b_\beta+|b_\alpha-b_\beta|$，前两项消失。最后一项把绝对差表示成两者各自超过阈值的指示之差的平方，再对阈值积分。代入后为
$-2\int(\sum_{b_\alpha>t}c_\alpha z_\alpha)^2dt$。展开 (5) 即得非负。把每份角权内部的根赋以相同数值，再取逼近极限，证明 (5)。

## 差通道的拆分

还有一个符号相反的版本。把 $x$ 换成 $\tilde x=2-x$，相应地取
$\tilde m=2-m$，$d\tilde\rho=\tilde x\,d\nu/\tilde m$，$\tilde L=\tilde m(\tau+2)/(\tau+\tilde m)$，由原公式定义 $\tilde Q,\tilde D$。取
$$
               \tilde f_i=-x(\log K_i)' .
$$
此时
$$
       \tilde Q(1,1)<0,\qquad
           \sum_{i,j} [-\tilde D(\tilde f_i,\tilde f_j)]
                                    (z_i-z_j)^2\ge0 .                 \tag{6}
$$
第一式由[二次球谐商的另一侧比较](series.md#球谐商的另一侧比较)给出。具体地，$\tilde Q(1,1)<0$ 等价于
$\operatorname{Var}_\nu x>(1-g)^2(1+g)/(N-g)$，即
$h_2>g(Ng-1)/(N-g)$，该文的 Jensen 不等式在非恒定角权下严格，因为角权在 $x$ 的非负幂展开至少有两项正系数。

对单根 $\tilde h_r=-x/(x+r)$，(2) 右侧的第二个读数变为
$$
    \tau\tilde h_r+\tilde x(2-\tilde x)\partial_{\tilde x}\tilde h_r
       =-(\tau-2)\frac{x}{x+r}-(2+r)\frac{x^2}{(x+r)^2}.
$$
它关于 $\tilde x$ 严格递增，故每个 $\tilde h_r$ 对总和的 $-\tilde D$ 读数严格正。$\tilde c_{\tilde h_r}=-\operatorname{Cov}_{\tilde\rho}(\tilde x,\tilde h_r)$ 为负，取 $-\tilde c$ 作正质量。归一化后的 $-\tilde D$ 仍随原参数 $r,s$ 各自不减。确实在单极比较中，取
$\tilde u=1/(\tilde x-2-r)=-1/(x+r)$，同样取 $\tilde v$。$\tilde h_r$ 与 $\tilde u$ 只差非零比例和加常数，且 $\tilde c_{\tilde u}>0$。归一化公式中 $\tilde m-2-r<0$，再乘上 $\tilde D$ 前面的负号，协方差比的系数仍为负。这个比仍是 $[(x+r)(y+r)]^{-1}$ 按原来双份权的均值，只须将 $\rho$ 改成 $\tilde\rho$，故随 $s$ 不增。于是与 (5) 完全相同的最大值核论证给出 (6)。
