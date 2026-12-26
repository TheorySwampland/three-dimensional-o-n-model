# 旋度势的三维初级首项与物理螺旋度二

**条件定理，研究推导待复核。** 采用[旋度势](period.md)的条件，特别先取 $B=0$。记 $b_{d,j}$ 为[球柱反足磁对](packet.md)的初级系数，$j$ 为偶数。只取每个重数空间中磁对可见的一份。令
$$
      J=j(j+1),\quad K=\sqrt{J(J-2)},\quad
      h=(d+j)/2,\quad k=(d-j)/2 .
$$
这里 $h,k$ 是该家族最高转动频率的两权。用 $z=\cosh\xi,\ w=\cosh\eta$，并写
$$
       a=\cosh((\xi+\eta)/2),\qquad
       c=\cos((\xi-\eta)/(2i)),\qquad
       x=ac,\quad t=\sqrt{a^2-1}\sqrt{1-c^2}
$$
于欧氏上半平面 $z=x+it,\ w=x-it$。给 $P$ 中每个三维初级及其全部后裔的贡献记号 $P_{d,j}$，在无穷远取常数为零。这里只需该贡献在无穷远的芽。置
$$
                  V_{d,j}(a,c)=
                       \frac{(a^2-c^2)^3}{(1-c^2)^2} P_{d,j}(z,w).
$$

## 结论

标量家族的贡献为零。$j\ge2$ 时，存在实系数 $r_{d,j}$，平方和不超过物理应力的一份二点常数 $\mathfrak T$，使
$$
 \begin{split}
         V_{d,j}(a,c)&= A_{d,j} a^{5-d} P_j''(c)
                                       +O_{d,j,c}(a^{3-d}),\\
         A_{d,j}&=
          \frac{8\,b_{d,j}\,r_{d,j}}{\pi K}\,
                 2^d\Gamma(k+1)\Gamma(h+3/2)
             \sqrt{\frac{\Gamma(d+1)\Gamma(d-3)}
                  {\Gamma(d+j)\Gamma(d-j-1)\Gamma(2d-2)}} .
 \end{split}                                                        \tag{1}
$$
$P_j$ 是 $P_j(1)=1$ 的 Legendre 多项式。首式适用于 $a\to\infty$，在 $-1<c<1$ 的紧片上一致。按[统一余量](period.md#两个统一余量) $d-j\ge\tau>1$，于是有
$$
    \boxed{\qquad
        |A_{d,j}|\asymp_\tau
            b_{d,j}|r_{d,j}|\,2^{-d}
                  \frac{d\,(d-j)^{5/4}}{\sqrt{J(J-2)}} .
             \qquad}                                                \tag{2}
$$
特别是固定自旋时右侧的多项式次数为 $9/4$。取 $E\ge2$，$L=1+E-j$，由[初级单位窗 (1)](belt.md#两条光锥坐标给全部自旋的初级谱界)还有
$$
     \sum_{|d-E|\le1} 2^d |A_{d,j}|
           \lesssim_\tau \frac{(E L)^\Delta}{(1+j)^{3/2}}
                   \left(\sum_{|d-E|\le1}|r_{d,j}|^2\right)^{1/2}.
                                                                    \tag{3}
$$
右端包含双重指标上可平方求和的因子。

## 一份家族的首项

写
$$
       S=T-\tfrac12 I\,\operatorname{tr}T,\qquad
                 B'_{ij}=\epsilon_{ikl}\partial_k S_{lj}.
$$
其为对称无迹、守恒的奇张量，见[两条守恒方程](period.md#两条守恒方程)。下文取 $x$ 为反射时间，$(x,t,y)$ 为正向轴，$X=(x,t,y)$ 为插入点，$R=|X|,\ u=X/R$。取源方向 $e_x$。记单位初级的轴向极化族为 $O(v)$，$\|O(v)\|_{\rm rad}=1$，
$\langle O(v),O(v')\rangle_{\rm rad}=P_j(v\cdot v')$。在无穷远对磁对作小球展开，其首项为 $b_{d,j}O(e_x)$。这是[三维家族分解](helicity.md#一个平面初级可能来自哪里)在两腿球中按能量取首项，之后与真实 $T$ 或其导数作平面分隔的配对。对正交的每个家族分别成立，微分与转动均可按同一平面分隔换入。伸缩到 $|X|=1$ 后，能量 $d+l$ 付 $R^{-d-l}$，应力旋度再付 $R^{-4}$。在 $l=1$ 的层上没有贡献，因反足磁对交换不变而奇数级平移后裔在空间反演下为奇，故下一项至少小两个幂。小球内留固定缓冲即给各固定阶的尾界。

在 $y=0,\ t>0$ 上先用球坐标 $u=(c_0,s_0,0)$，$c_0=\cos\theta,\ s_0=\sin\theta$。取球基 $e_r=u,\ e_\theta=(-s_0,c_0,0),\ e_\varphi=(0,0,1)$。对首项 $b_{d,j}\langle B'(X) O(e_x;0)\rangle$，提去 $R^{-d-4}$ 后只有
$$
       B'_{r\varphi}=\alpha\,s_0 P_j'(c_0),\qquad
       B'_{\theta\varphi}=\beta\,s_0^2 P_j''(c_0)                  \tag{4}
$$
及其转置。这里及下文 $\alpha,\beta$ 已含 $b_{d,j}$。理由是固定 $u$ 后，关于 $u$ 轴转动的频率在一径一切和切向无迹上分别为一和二，初级的相应极化各一份。由空间反射的奇性，只留比普通梯度、无迹二阶导数各转九十度的分量。纯径与切向迹是频率零的奇分量，初级不含。也可直接绕 $u$ 展开 $P_j(v\cdot u)$ 的一、二阶球面导数。标量初级无此二频，故整份二点为零，平移后裔也为零。

守恒沿 $\varphi$ 的分量是
$$
        -(d+1)B'_{r\varphi}
            +(\partial_\theta+2\cot\theta)B'_{\theta\varphi}=0 .
$$
这可沿球基求散度，径向导数给 $-d-4$，两条切向的球基导数合计给三。由 Legendre 方程的导数得 $\alpha=(J-2)\beta/(d+1)$。

按[原函数的导数](period.md#内段的平移归一)，若 $J_1=B'_{xy},\ K_1=B'_{ty}$，则
$$
          P_x=-8t^2 K_1,\qquad P_t=8t^2 J_1,\qquad
                         P_R=-8t^2 B'_{\theta\varphi}
$$
这里恢复了全部 $R$ 次数。这一微分形式在每个家族分别闭合，因为只用守恒与轴对称。由 (4) 及无穷远的常数选择，
$$
          P_{d,j}=
         \frac{8\beta}{d+1}R^{-d-1}s_0^4 P_j''(c_0)
                           +O_{d,j,c_0}(R^{-d-3}).
$$
$R^2=a^2+c^2-1$，$c_0=ac/R$。故 (1) 的首式成立，$A_{d,j}=8\beta/(d+1)$。以下确定 $\beta$ 的绝对归一与可平方和性。

## 静止系的对角常数

用[开锥的物理 Gram 密度](helicity.md#同一份物理谱)，记核为
$$
       \int e^{-xE+iY\cdot p}
                           \mathcal M(E,p)\,\frac{dE\,d^2p}{(2\pi)^2},
                        \qquad Y=(t,y).
$$
与该文相比只明确 Fourier 常数。因而在 $x=1$ 积分全部 $Y$ 等价于把 $\mathcal M(E,0)$ 对 $e^{-E}\,dE$ 积分。对下面的所有配对都可先给空间积分加高斯截断，再以任意小的倒宽度逼近 $p=0$，用[静止系积分](helicity.md#在静止系计算权重)的开锥连续性证明即可。此处只多了对物理 $T$ 的一次导数，开锥中是线性乘子。

令 $e=(0,1,i)/\sqrt2$，$\mathfrak T E^3$ 为 $T(e,e)$ 与其反射共轭的静止 Gram 密度。$B'(e,e)$ 在静止系只留下时间导数乘极化上的四分之一转动，故其反射平方密度为 $\mathfrak T E^5$。初级取绕 $x$ 轴的频率二单位向量，静止系反射平方密度为 $M_{d,j} E^{2d-3}$，其中
$$
           M_{d,j}=\frac{\pi\,\Gamma(d+1)\Gamma(d-3)}
                    {\Gamma(d+j)\Gamma(d-j-1)\Gamma(2d-2)}.         \tag{5}
$$
具体地，[螺旋度权重 (5)](helicity.md#在静止系计算权重)中的极化 $(i,\cos\varphi,\sin\varphi)^{\otimes j}$ 在欧氏单位初级上的频率 $s$ 平方是 $2^{-j}\binom{2j}{j+s}$，由 $(1+\cos\varphi)^j$ 的 Fourier 系数得出。在 $x=1$ 的空间积分中，该文计算的零次项在此平方外另给 $\pi/(d+j-1)$，全部项与零次项之比为
$$
         \frac{\Gamma(d-1+s)\Gamma(d-1-s)}
                        {\Gamma(d+j-1)\Gamma(d-j-1)} .
$$
用 $s=2$ 并除以 $\Gamma(2d-2)$ 即得 (5)。

## 静止系的交叉常数

使用同一 $e$，与 $B'(e,e)$ 配对的初级极化取使球谐为
$$
      f(c_0)e^{-2i\varphi},\qquad
          f(c_0)=\frac{(1-c_0^2)P_j''(c_0)}{K} .
$$
这是轴向单位初级的频率负二分量，归一因子来自球谐加法公式中的 $\sqrt{(j-2)!/(j+2)!}=1/K$。即将 (4) 的源极化改为单位频率态，仍暂保留因子 $b_{d,j}$。令 $S_0$ 为球切平面正九十度旋转，$S_0 e_\theta=e_\varphi$。对一般球谐 $F$，(4) 的一径一切部分和二切部分分别为
$$
         -\beta\frac{J-2}{d+1} S_0\nabla F,\qquad
             \beta\big(S_0\nabla^2 F+(S_0\nabla^2 F)^t\big).
$$
这是先在轴向源上使用 (4) 再旋转及线性组合所得。

以下以 $c$ 暂代 $c_0$，$s=\sqrt{1-c^2}$。在球基下
$e=e^{i\varphi}(s,c,i)/\sqrt2$。对 $F=f(c)e^{-2i\varphi}$，去掉共同相位后的梯度为 $(-s f',-2i f/s)$，Hessian 的 $\theta\theta,\varphi\varphi,\theta\varphi$ 分量依次为
$$
           s^2 f''-c f',\qquad
                -4f/s^2-c f',\qquad
                         2i(f'+cf/s^2) .
$$
因此两极化收缩后，提走 $i\beta R^{-d-4}$ 所留函数为
$$
       \frac{J-2}{d+1}\big((1-c^2)f\big)'
                +c(1-c^2) f''-2(c^2+1)f'+2cf .
$$
在 $x=1$ 的空间积分里，$R=1/c$，径向面积给 $2\pi c^{-3}\,dc$。令 $I$ 表示上式乘 $c^{d+1}$ 在 $(0,1)$ 的积分。分部积分，利用 $f(1)=0$ 和二阶项系数的零点，有
$$
 \begin{aligned}
   I&=\frac{(d+2)(d+3)-J}{K}
                 \int_0^1 c^d(1-c^2)^2 P_j''(c)\,dc\\
    &=\frac{K\sqrt\pi\,\Gamma(d+1)}
                      {2^{d+1}\Gamma(k+1)\Gamma(h+3/2)} .
 \end{aligned}                                                       \tag{6}
$$
末行用 Rodrigues 公式
$$
       (1-c^2)^2 P_j''(c)=
          \frac{K^2(-1)^{j-2}}{2^j j!}
                          \partial_c^{j-2}(1-c^2)^j .
$$
将导数移到 $c^d$，Beta 积分及倍角式给首行积分为
$K^2\sqrt\pi\,\Gamma(d+1)/(2^{d+3}\Gamma(k+2)\Gamma(h+5/2))$，再用 $(d+2)(d+3)-J=(d-j+2)(d+j+3)$。端点项由 $d>j+1$ 消失。

故去掉 $b_{d,j}$ 后，静止系交叉密度为
$$
        i\,\frac{\beta}{b_{d,j}}\,
               \frac{2\pi I}{\Gamma(d+2)} E^{d+1}
                         =i r_{d,j}\sqrt{M_{d,j}}\, E^{d+1}.
$$
以此固定 $r_{d,j}$ 的相位，若反射共轭的次序相反可一并取共轭。不同家族在每个开锥动量正交，故对任意有限表用 Gram 正性得到 $\sum r_{d,j}^2\le\mathfrak T$。解出 $8\beta/(d+1)$ 得 (1)。

最后由 Gamma 倍角式，
$$
 \begin{split}
    \frac{\Gamma(k+1)}{\sqrt{\Gamma(2k-1)}}
                      &\asymp_\tau 2^{-k} k^{5/4},\qquad
    \frac{\Gamma(h+3/2)}{\sqrt{\Gamma(2h)}}
                      \asymp_\tau 2^{-h} h^{5/4},\\
   \sqrt{\frac{\Gamma(d+1)\Gamma(d-3)}{\Gamma(2d-2)}}
                      &\asymp_\tau 2^{-d} d^{-1/4}.
 \end{split}
$$
合并 $h\asymp d$ 得 (2)。在单位窗内对 $b_{d,j}|r_{d,j}|$ 用 Cauchy 即得 (3)。
