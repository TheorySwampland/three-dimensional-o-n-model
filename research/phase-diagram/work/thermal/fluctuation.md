# 慢变外场全部固定阶的首个涨落修正

沿用[非线性变分式](texture.md)的三维最近邻模型，$N\ge2$，$J$ 为有序紧区间，$h=R^{-2}$，$D=\partial_\beta$。本页给出任意固定阶场波响应的首个修正。只使用有限次微分后出现的热核迹，不要求在非零慢变场上先定义行列式。研究推导，待复核。

## 结论

令 $C_j$ 为真实的 $h^{j-1}$ 倍每点 $j$ 阶源累积量，$C_j^*$ 为[变分值](texture.md#变分式的系数)的相应系数。原始频率 $q_l$，缩放频率 $p_l=R q_l$，总动量为零。则 $p_l$ 在任意固定紧集、$j\ge1,k\ge0$ 固定时，
$$
 \boxed{\qquad
    D^k C_j =
       D^k\left[C_j^*+R^{-1} C_j^{(1)}\right]
                                      +O_\epsilon(R^{-5/4+\epsilon}).
 \qquad}                                                            \tag{1}
$$
右边的系数在 $\boldsymbol p$ 处取值。下文给出 $C_j^{(1)}$ 的热核公式。式 (1) 还允许任意固定阶缩放频率导数，以及一次固定原始频率的 $h\partial_h$。特别是一、二阶横向谱部分给出[刚度的平方根场修正](correction.md)。这里未把任意固定阶的余量对阶数求和。

## 切向算子

暂记 $H=e+g$ 为物理尺度上的无量纲场，$g$ 是小的实三角多项式表。先取共同周期，所有运算在系数零点作固定有限阶微分。最大点 $n$ 满足
$$
      \rho\Delta n+mH=\Lambda n,\qquad
        \Lambda=m H\cdot n-\rho|\nabla n|^2 .
$$
取 $n^\perp$ 的正交架 $E=(E_1,\ldots,E_{N-1})$，在 $e$ 邻域光滑依赖于 $n$，$n=e$ 时取常架。写 $d_0=N-1$。定义
$$
 \begin{aligned}
     A_\mu&=E^{\mathsf T}\partial_\mu E,\qquad
     V=\Lambda I+\rho\sum_\mu
                   (E^{\mathsf T}\partial_\mu n)(E^{\mathsf T}\partial_\mu n)^{\mathsf T},\\
     L&=-\rho\sum_\mu(\partial_\mu+A_\mu)^2+V .
 \end{aligned}
$$
$V$ 在本页专指势矩阵。以 $E v$ 表示一个切向变分，负 Hessian 的二阶型是 $\rho|\nabla(Ev)|^2+\Lambda |v|^2$ 的积分，按切向、法向分开就得到 $L$。$L_0=-\rho\Delta+m$ 乘恒等，表示 $g=0$ 时的算子。

用 $\operatorname{Tr}_{\rm av}$ 表示全空间上每单位体积的迹。对于展开所得的每个热核项，它等于内指标取迹后对核的对角值作一个周期的平均，也等于在动量 $Q$ 上取输入、输出都为 $Q$ 的乘子，按 $d^3Q/(2\pi)^3$ 积分。这样不把中间动量限制在外场的离散频率上。实际使用的展开为
$$
   e^{-tL}=\sum_{l\ge0}(-t)^l
      \int_{\substack{\alpha_i\ge0\\ \alpha_0+\cdots+\alpha_l=1}}
          e^{-\alpha_0 tL_0}\mathcal P e^{-\alpha_1t L_0}\cdots
                         \mathcal P e^{-\alpha_l t L_0}\,d\alpha ,
             \qquad \mathcal P=L-L_0,                               \tag{2}
$$
单纯形体积为 $1/l!$。在基点的第 $j$ 阶系数中只保留 $l\le j$。每个系数由有限个频移、一次微分及普通高斯乘子组成。可把 (2) 直接定义成相应系数，满足热方程与初值，由逐阶常系数方程的变分公式即可。因而相似变换也按阶数成立。

以下记号在各个场系数上解释，
$$
 \boxed{\qquad
   \mathscr P_1(H)=\frac12\int_0^\infty
    \left[\operatorname{Tr}_{\rm av} e^{-tL}
          -(4\pi\rho t)^{-3/2}
             \big(d_0-t\,\mathrm{Av}\operatorname{tr}V\big)\right]
                        \frac{dt}t .
 \qquad}                                                            \tag{3}
$$
$C_j^{(1)}$ 定义为 (3) 对 $j$ 枚带编号的外场波各微分一次的值。基点的零阶常数为
$$
        \mathscr P_1(e)=\frac{N-1}{12\pi}(m/\rho)^{3/2},
$$
对 $\int_0^\infty(e^{-mt}-1+mt)t^{-5/2} dt$ 分部两次可得。

## 收敛、换架和缩放

给出 (3) 的短时间抵消。$\mathcal P$ 的一阶微分部分是 $-2\rho A_\mu\partial_\mu$，零次部分是
$$
                  V-mI-\rho\sum_\mu(\partial_\mu A_\mu+A_\mu^2).
$$
对 (2) 的每项，取掉 $(4\pi\rho t)^{-3/2}$，余下表达式在 $t=0$ 为非负整数次的级数。具体地，热乘子相乘的指数为
$$
        -tm-t\rho\sum_i\alpha_i |Q+\omega_i|^2 ,
$$
$\omega_i$ 是已用动量的部分和。平移 $Q$ 后是中心高斯乘上对 $t$ 解析的因子；至多 $l$ 次的动量多项式按高斯矩积分，每两个一次动量至多付 $t^{-1}$。与 $t^l$ 合并，最早的次数为 $\lceil l/2\rceil$。

在常数和一次系数中，$l=0$ 给 $d_0-tmd_0$。$l=1$ 只读零频，得到
$$
        -t\,\mathrm{Av}\operatorname{tr}
                       (V-mI-\rho\textstyle\sum_\mu A_\mu^2).
$$
$l=2$ 只有两个一次微分部分的乘积能贡献一次系数。取中心高斯二次矩 $\delta_{\mu\nu}/(2\rho t)$，乘 $t^2(-2\mathrm i\rho)^2/2$，即得 $-t\rho\,\mathrm{Av}\operatorname{tr}\sum_\mu A_\mu^2$。于是 (3) 中方括号在零点为 $O(t^{1/2})$。无穷端由 $m>0$ 的指数衰减和两个显式项可积。对外部频率及 $\beta$ 的固定阶导数同样成立，因为有限个频移在紧集上有界，$\rho,m$ 均光滑且离零。由此各阶系数可连续延至任意实频率。

更换正交架使 $L$ 按逐点正交矩阵共轭，$V$ 同样共轭。共轭的热核在对角线上迹不变，故 (3) 不依赖选架，尤其在整体内部旋转下不变。若在未缩放坐标中用 $H_{\rm raw}(x)=h H(x/R)$，则相应最大点为 $n(x/R)$，切向算子在新坐标下变为 $hL$，势为 $hV$。每单位体积的迹多出 $R^{-3}$，热时间换元后两项减项的变换完全相同。因此 (3) 在未缩放坐标的值为 $h^{3/2}\mathscr P_1(H)$，按 $h$ 除后正是 (1) 中的 $R^{-1}$ 尺度。

## 一条单位长度方程决定首个修正

写 $\mathscr P_0$ 为变分值，加回未扣除的常数，使导数为 $a_0=mn$。以每点平均作内积，对 $\mathscr P_1$ 的场导数记为 $a_1$。这里也只在系数上使用这个记法，即按给定输出频率添一枚反向的测试波。沿着 $H\mapsto H+u a_0$，最大点 $n$ 不动，$\Lambda$ 增加 $u m^2$。因此
$$
  \mathrm{Av}\,(a_0\cdot a_1)
       =-\frac{m^2}2\int_0^\infty
             \left[\operatorname{Tr}_{\rm av}e^{-tL}
                         -(4\pi\rho t)^{-3/2}d_0\right]dt .          \tag{4}
$$
确实热算子只乘 $e^{-u m^2t}$，显式势减项也要微分。对 $j\ge1$ 枚外部场再求导，右边正是
$$
     b_j=-\tfrac12\int_{\mathbb R^3}
          \sum_b C^*_{j+2}(\boldsymbol p,Q,-Q;\boldsymbol b,b,b)
                                     \frac{d^3Q}{(2\pi)^3}.         \tag{5}
$$

核对 (5) 的积分交换。由切向变分，$\mathscr P_0$ 对两枚实空间场的 Hessian 为 $m^2 E L^{-1}E^{\mathsf T}$，故可在 (2) 的热核两侧放上 $E,E^{\mathsf T}$，每个 $Q$ 下先沿 $t$ 积分。这个表达的内指标对角迹对 $Q$ 为偶函数，因为原始实核满足转置对称，微分及极化仍然如此。$t$ 在 $(0,1]$ 时，对 $j\ge1$ 阶系数，取掉 $e^{-mt-\rho t|Q|^2}$ 后，$l=0$ 项不含 $t$ 的部分严格为零，因 $\operatorname{tr} E E^{\mathsf T}=d_0$。剩下的项及 $l=1$ 的一次动量项中，所有仅含一份 $tQ$ 且不另带 $t$ 的项在取偶部时消失。因此对 $t\le1$ 有界
$$
             C_j t\big(1+(\sqrt t |Q|)^{C_j}\big)e^{-c t|Q|^2}.
$$
更具体地，对有限个频移，取掉中心热因子后，剩余的指数是 $t$ 和 $tQ$ 的有界系数线性式。对它在 $(0,0)$ 展开到一次，余项至多为 $C(t^2+t^2|Q|^2)e^{C(t+t|Q|)}$。各微分因子乘入 $t$ 后本身也是同样的线性式，吸收回中心热因子即得所列上界。$t\ge1$ 时可用 $C_j(1+t+|Q|)^{C_j}e^{-mt-\rho t(|Q|-C_j)_+^2}$。由此绝对可积，先积分 $t$ 后的尾为 $O((1+|Q|)^{-4})$。先积分 $Q$ 时两侧的正交架在核对角取迹后消去，得到 (4) 所用的迹。故 (5) 成立。

另一方面，在真实模型的小场上对
$$
                 \frac1{2V}\sum_x (\mu_H s_x)\cdot(\mu_H s_x)
$$
取 $j\ge1$ 枚场波导数，所得为[变分式的 $B_j$](texture.md#场波系数满足的方程)。有
$$
             B_j=R^{-1} b_j+O_\epsilon(R^{-5/4+\epsilon}).           \tag{6}
$$
这正是[留连续变分式的迹 (4)](correction.md#只留连续变分式的迹)的同一证明。该证明先前只算 $j=1,2$，但[扩大动量范围的估计 (3)](correction.md#一条频率较大的腿)和[较短频带的总和 (2)](short.md#结论)都允许所有固定 $j$。这里已在上段验证 $O((1+|Q|)^{-4})$ 的尾。取无场微分的矩时无需用 (5)。温度及缩放频率的固定阶微分仍可作在 (6) 上，对原量先用[任意阶变温 (5)](smoothness.md#为什么保留当前中心)及[频率插值](motion.md#体量与插值规则)，对极限项用 (4)。

## 三次以上的外部腿

令 $\widetilde C_j=C_j^*+R^{-1} C_j^{(1)}$，相应一阶场均值 $\widetilde M$。以这些系数代入[变分式的等式 (4)](texture.md#场波系数满足的方程)的右侧，记所得为 $\widetilde B_j$。则
$$
       \widetilde B_j=R^{-1} b_j+O(R^{-2}),\qquad j\ge1 .
$$
确实按未缩放坐标的计算，$\widetilde B_j$ 是平均长度平方
$\mathrm{Av}\,(a_0+R^{-1}a_1)^2/2$ 的第 $j$ 阶导数。零阶的 $a_0^2$ 为常数，交叉项由 (4)、(5) 给 (5) 的积分。相同的缩放还保证，当一枚腿为常量纵向场时，$\widetilde C_j$ 和 $\widetilde C_{j-1}$ 满足[少一枚场腿的微分公式](texture.md#低到二次的动量多项式)，横向则用整体正交不变性。

给出起始的 $j=1,2$。在共同旋转下 $\widetilde C_1$ 只有纵向分量，(3) 的常场值按场长度的 $3/2$ 次方变化，故 $\widetilde M=m+2d/R$，$d=(N-1)(m/\rho)^{3/2}/(16\pi)$。由[场修正 (1)](correction.md#结论)得到 (1) 的 $j=1$。对 $j=2$，各内轴的交量由定向对称性消失，只核对两同轴腿。零频用上述单腿公式已足够，记 $\mathcal E=C_2-\widetilde C_2$，在定 $q$ 的微分方程中有
$$
       \big(h\partial_h-1+(C_2+\widetilde C_2)/M\big)\mathcal E
                                     = O_\epsilon(R^{-5/4+\epsilon}).
                                                                    \tag{7}
$$
这由 $B_2=M(h\partial_h-1)C_2+C_2^2$ 与同样的带波浪式相减即可，因为 $M-\widetilde M$ 有所需精度，余项也可作固定阶缩放频率及温度微分。

对纵向，$C_2,\widetilde C_2=O_\epsilon(R^{-1+\epsilon})$，前者由[单腿式](reading.md#结论)，后者主项为零。从充分大的固定 $R_0$ 开始，传播因子至多为 $(r/R)^{3/2}$，即可积分 (7)。对横向，低到二次的 Taylor 多项式还要另算一个系数。记 $u$ 为 $C_2(p,-p)$ 在 $p=0$ 处沿第一轴的二次项系数，写 $\widetilde u$ 为相应的近似系数。则 $u=-\rho(h)$。对 $\widetilde B_2$，同样有
$$
              [p_1^2]\widetilde B_2
                         =\widetilde M h\partial_h\widetilde u .
$$
这里微分保持缩放动量的二次项系数本身作为 $h$ 的函数；从未缩放式换回时，$h\partial_h |p|^2=-|p|^2$ 恰好抵消另一个项。由[已算的 (5)](correction.md#迹的计算)，$[p_1^2] b_2=-mc/2$，$c=(N-2)\sqrt{m/\rho}/(4\pi)$。$\widetilde u$ 恰为 $-\rho$ 加一个 $R^{-1}$ 的倍数，所以 $\widetilde u=-\rho-c/R$，与[已证的刚度修正](correction.md#结论)相差 $O_\epsilon(R^{-5/4+\epsilon})$。由此 (7) 左边所用 $\mathcal E$ 的二次 Taylor 多项式有该上界。

现在与[扣去二次后的积分](texture.md#允许二次增长的积分)完全同算。对 $j=2$ 横向，(7) 的传播因子至多 $C(R/r)^2$，因为 $C_2/M\le1$ 且 $\widetilde C_2/M\le1+C/r$。高阶项保留 $P^4$ 后积分
$$
       \int_{R_0}^R (R/r)^2(P r/R)^4 r^{-5/4+\epsilon}
                             \frac{dr}r\le C_\epsilon P^4 R^{-5/4+\epsilon}.
$$
对 $j\ge3$，由 (6) 及 $\widetilde B_j$ 的估计，场方程的余项改为 $R^{-5/4+\epsilon}$。低到二次 Taylor 多项式仍由一枚零频腿确定，用较低阶的结果即可。依次积分，得 (1) 的 $k=0$ 情形。所用的定 $q$ 的一次场微分由各自的方程随同传递。最后，任意固定阶温度导数的旧误差 $O_\epsilon(R^{-1+\epsilon})$ 见[变分系数 (2)](texture.md#结论)，由高阶温度插值即可保留新的误差到任意小幂。频率导数同理。
