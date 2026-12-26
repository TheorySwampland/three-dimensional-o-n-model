# 给定单臂的真实场端以后，贯穿数的分布只删一个伯努利因子

**研究推导，待复核。** 有限铁磁 XY 图，两组非负外场 $h^0,h^1$，$h=h^0+h^1$。从一枚格点 $x$ 引一条实际单色路到场端，记录到达的组 $J$，再在该路的余图上抽两端贯穿数。此数给定 $J$ 的概率母函数，是原图母函数删去一个随机线性因子的混合，允许删去常数一。不会把随机余图逐份与这样的删除等同。

## 两端角与删路

以 $c$ 表两组端角之差的余弦，记
$$
             G(c)=Z(c)/Z(1),\quad H(c)=-\log G(c),\quad
             T=G'(1).
$$
配分先在两组真实方向上定义。由[相对角的零点](../../lee/phase/angle.md#相对转角的零点)，$G$ 是整函数，其零点只在 $(-\infty,-1]$，在 $[-1,\infty)$ 严格正。由[实色场路](../arm/angle.md#有限图公式)，$G(c)$ 是实际贯穿数 $N$ 的母函数，$T=K_h(h^0,h^1)$。写
$$
 m_x=K_h(x,h)>0,\qquad \mathbb P_x=\mu_{xh,h}/m_x,\qquad
                 \pi_j=\mathbb P_x(J=j)=K_h(x,h^j)/m_x .
$$
沿 $\mathbb P_x$ 抽出的余振幅表记为 $p$，$G_p,H_p,T_p$ 用相同外场但按该表削弱所有读数、场和键。对 $j=0,1$ 令
$$
           M_j(c)=\mathbb E_x[\mathbf1_{\{J=j\}}G_p(c)] .
$$
这是一个总质量 $\pi_j$ 的实际计数母函数。固定有限图，所有这些母函数的级数在紧集上一致绝对收敛，因场腿数由场指数的级数支配，且余图在对齐时的配分至少为一。

## 一份概率测度

有 $[0,1]$ 上概率测度 $\rho$。记
$$
            \omega_0(s)=s,\qquad \omega_1(s)=1-s,\qquad
            \lambda(s)=2s(1-s).
$$
则对 $-1<c<\infty$，
$$
 \boxed{\begin{aligned}
   \frac{M_j(c)}{G(c)}
       &=\mathbb E_x[\mathbf1_{\{J=j\}}e^{H(c)-H_p(c)}]
         =\int\frac{\omega_j(s)\,d\rho(s)}{1-(1-c)\lambda(s)},\\
  \pi_j&=\int\omega_j\,d\rho,\qquad
   \mathbb E_x[\mathbf1_{\{J=j\}}(T-T_p)]
                    =\int\omega_j\lambda\,d\rho .
 \end{aligned}}                                                     \tag{1}
$$
除 $\lambda=0$ 以外，$\lambda$ 的支撑只可能在 $G(1-1/\lambda)=0$ 的位置。特别 $\rho$ 没有 $s=1/2$ 的原子。对 $\pi_j>0$，从 $\omega_j\,d\rho/\pi_j$ 取 $s$，删去 $G$ 的因子 $1-\lambda+\lambda c$，所得母函数再平均正是 $M_j(c)/\pi_j$。

在[相邻荷比 (1)](adjacent.md#任意整数背景)取 $P=0$，无初始实流偏移。端角变量在第一组取一，在第二组取 $z$，即 $V=I+(z-1)E$，$E$ 是到达组一的坐标投影。$F(1)=m_x$。对 $w=\Pi E e$ 取自伴压缩 $\Pi E\Pi$ 在 $w$ 上的谱测度 $\nu$，谱在 $[0,1]$。对 $z>0$ 有
$$
        \frac{F(z)}{m_x}
          =1+\pi_1(z-1)-(z-1)^2
                    \int\frac{d\nu(s)}{1+s(z-1)}.                    \tag{2}
$$
其中的一阶系数由真实单臂抽取直接给出。具体地，把 $x$ 的一枚复腿按实色展开，它必须接一枚场腿，终端在组一时给 $z$。余图保留实场的全部配对。因此对 $|z|=1$、$z>0$ 都有
$$
          \frac{F(z)}{m_x}
              =\frac{M_0(c)+z M_1(c)}{G(c)},\qquad
                     c=(z+1/z)/2 .
$$
在单位圆以外可由有向级数延拓，或直接将外端取双线性单位向量 $((z+1/z)/2,(z-1/z)/(2\mathrm i))$。在 $z=1$ 有 $dc/dz=0$，故一阶系数确为 $\pi_1$。

用 (2) 的左端在正半轴非负，分别在 $z\downarrow0$ 与 $z\uparrow\infty$ 用 Fatou，后者先除以 $z$，得
$$
           \int\frac{d\nu(s)}{1-s}\le\pi_0,\qquad
           \int\frac{d\nu(s)}s\le\pi_1 .
$$
在 $(0,1)$ 取 $d\rho=d\nu/(s(1-s))$，两式的差额分别放在 $1,0$。这是一份概率测度，满足 (1) 第二行的 $\pi_j$ 式。由 (2) 及解析性，对不在非正实轴上的 $z$ 有
$$
           \frac{F(z)}{m_x}
             =\int\frac{z}{1-s+s z}\,d\rho(s)
             =\int\frac{s+(1-s)z}{1-(1-c)\lambda(s)}\,d\rho(s).
$$
分别代入 $z$ 和 $1/z$，分出两系数，即得 (1) 第一行。$c=1$ 时按连续性取值。余下一式在该点微分即可。

把 $\omega_j\,d\rho$ 经 $\lambda$ 推到 $[0,1/2]$，它的 Cauchy 变换在 $\xi\notin[0,1/2]$ 恰为
$$
             \frac{M_j(1-1/\xi)}{\xi\,G(1-1/\xi)} .
$$
在每个 $\xi>0$ 且分母不为零的实区间，上式可解析延拓且实值。故推前测度在此为零，可直接积分负虚部再令虚部参数从上半平面降到零，用 Poisson 核逼近。对 $j$ 求和即得所称支撑。按[相对角零点分解](../../lee/phase/angle.md#相对转角的零点)，其余线性因子仍是伯努利母函数，指数部分若有则为 Poisson 母函数。也可在有限截断中取收敛至该零点的一枚根，除去其线性因子后再让截断趋于无穷。

## 两端压强的比较

设 $A_j=\mathbb E_x[\mathbf1_{\{J=j\}}(T-T_p)]$。由相位单调性，$T-T_p\ge0$，$-1\le c\le1$ 时 $H(c)-H_p(c)\ge0$，而 $c\ge1$ 时由[纯虚偏移](../../lee/potential.md#纯虚偏移的单调性)符号相反。对 $c>-1$，用 (1) 得
$$
 \boxed{\quad
  \min\left(1,\frac2{1+c}\right) A_j
 \le \mathbb E_x\left[\mathbf1_{\{J=j\}}
               \frac{e^{H(c)-H_p(c)}-1}{1-c}\right]
 \le \max\left(1,\frac2{1+c}\right) A_j .
 \quad}                                                            \tag{3}
$$
$c=1$ 取极限。若 $-1<c\le1$，还有
$$
         \mathbb E_x e^{H(c)-H_p(c)}
                  \le \sqrt{2/(1+c)},\qquad
         0\le A_0+A_1\le\pi_0\pi_1 .
$$
第一式令 $z=e^{\mathrm i\theta}$，$\cos\theta=c$，用 $|F(z)|\le m_x$ 与 $\Re(e^{-\mathrm i\theta/2}F(z))/m_x$ 的两项表示。第二式把同一模上界在零角展开到二阶。特别是条件于一个极少出现的端点组后，角曲率损失的均值仍不超过到达另一组的原始概率。对任意非负整数 $k$ 还可以在 (1) 直接读取
$$
       (-1)^k\left.\frac{d^k}{dc^k}
                   \frac{M_j(c)}{G(c)}\right|_{c=1}
                         = k!\int\omega_j\lambda^k\,d\rho .
$$

## 任意端表

现在允许任意多组场端，仍为实正场。记 $V,V_p$ 为端角的相位曲率矩阵，$J$ 为实际到达的组，$\pi$ 为其分布。对任意实表 $b$ 有
$$
           b^{\mathsf T}\mathbb E_x(V-V_p)b
                  =2\|\Pi b e\|^2\le\operatorname{Var}_\pi b .       \tag{4}
$$
左边为非负。的确令
$$
  L(b)=\log\frac{Z(0;b)}{Z(0;0)},\qquad D_p(b)=L(b)-L_p(b),
$$
其中 $b$ 是实流偏移而非实角。同样的实色抽取给
$$
                 \frac{F(e^b)}{F_0}
                     =\mathbb E_x e^{b_J-D_p(b)}.
$$
实流的 $L$ 与 $L_p$ 在零点的一阶导数均为零，二阶导数分别为 $V,V_p$。取对数的二次项与[相邻荷比 (3)](adjacent.md#一枚外端的费用)比较即得等号。用物理角上的磁化模上界得最后的不等式。

因而对逐项严格正的实表 $u=e^b$，有
$$
 \frac{u^{\mathsf T}\mathbb E_x(V-V_p)u}{2\max_j u_j}
   \le \mathbb E_x\left[u_J(1-e^{-D_p(b)})\right]
   \le \frac{u^{\mathsf T}\mathbb E_x(V-V_p)u}{2\min_j u_j}.
$$
这是[压缩逆的表达式 (1)](adjacent.md#任意整数背景)及 (4)，两侧用压缩算子的谱界。物理角 $u_j=e^{\mathrm i a_j}$ 在长度 $d<\pi$ 的弧内时，写 $D_p^{\rm ang}(a)$ 为原图的负对数相位配分比减去余图的同一量，则
$$
     \mathbb E_x(e^{D_p^{\rm ang}(a)}-1)
       \le \frac{u^*\mathbb E_x(V-V_p)u}{2\cos^2(d/2)} .
$$
确实压缩逆的范数至多为 $\sec(d/2)$，而共同去掉弧中心的相位后，
$\mathbb E_x[u_J(e^{D_p^{\rm ang}}-1)]$ 的实部至少为左边乘 $\cos(d/2)$。这里用到 $D_p^{\rm ang}\ge0$。这些公式只在一枚真实单臂的删路下比较，尚未给双硬端的中段占据下界。
