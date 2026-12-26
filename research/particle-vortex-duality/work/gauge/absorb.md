# 任意有界局部质量变化下的二点算子

**研究推导，待复核。** 用[频带迹](response.md)的 $U_r,R_r,\alpha=e^2r$。正齐次基线 $c$ 先给物理质量平方增量 $c/r^2$，取任一周期聚点或单侧真空，然后在重标坐标中加实有界紧支表 $p$。实际改权为
$$
             d\mathbb P_{r,c;p}
                  =\frac{e^{-U_r(p)/2}}{\mathbb E_{r,c} e^{-U_r(p)/2}}
                                   d\mathbb P_{r,c}.
$$
等价地，在格点极限前按[真实改权](thermal.md#结论)加 $r^{-2}p(\cdot/r)$，一般可测表用胞平均。写
$$
       A_{r,c;p}[h]=\alpha^{-1}\mathbb E_{r,c;p} R_r(h)^2,\qquad
       A_{c+p}^*[h]=\int e^{-(cu+O_p)/2}\Phi_{b_h}^2\,d\Lambda ,
$$
其中 $\operatorname{curl} b_h=P_T h$。后者由 $e^{-\gamma u/2}$ 下的积分连续性定义于全部 $L^2$，参见[极化 (1)](screening.md#极化与全窗极限)。这里 $u$ 为桥时长。

## 结论

固定 $0<\gamma<C$ 和任一紧盒 $D$。则
$$
 \boxed{\quad
    \sup\left\{\|A_{r,c;p}-A_{c+p}^*\|_{2\to2}:
           \operatorname{supp}p\subset D,\quad
                    \gamma\le c+p\le C\right\}\longrightarrow0 .
 \quad}                                                            \tag{1}
$$
上确界也包括所有所列基线律。允许质量表随 $r$ 任意改变，甚至在该坐标的任意小尺度振荡。若 $c_r\to c$、$p_r\rightharpoonup^*p$ 于 $L^\infty(D)$，则两算子都在算子范数下趋于 $A_{c+p}^*$。这是局部扰动的全空间算子命题。本页保留严格正的背景和总表下界。[非齐次局部律](profile.md)本身允许零质量。

## 热窗的弱星连续性

先限压强可微点及单侧真空，令 $c_r\to c>0$。对支在固定盒的有界实表 $a_r\rightharpoonup^*0$，
$$
                  \mathbb E_{r,c_r}|U_r(a_r)|^2\longrightarrow0 .   \tag{2}
$$
均值用[大质量均值](asymptotic.md#结论)。中心化协方差是差变量的非负测度 $\nu_r$，在原点无质量，原点外的密度为
$$
             C_r(x)=(4\pi |x|)^{-1}\int e^{-M|x|}\,d\sigma_r(M)
$$
对某个正测度，由[热场无白噪声项](atom.md#结论)、[标量谱表示](../diagonal/scalar.md#结论)及所选真空的遍历性得。这里已把坐标及场值重标吸收到谱内。由[齐次窗口定理](crossover.md#结论)，对任意一固定光滑紧支测试，二阶矩趋于有质量 Wick 平方的二阶矩。令 $\theta$ 为非负光滑切口，在半径二的球上为一，取 $\theta_\delta(x)=\theta(x/\delta)$。球交叠体积给
$$
       \limsup_{r\downarrow0} \nu_r(B_\delta)
           \le C\delta^{-3}
                 \lim_{r\downarrow0}\operatorname{Var} U_r(\theta_\delta)
           \le C\delta .
$$
最后用 Wick 协方差受 $C|x|^{-2}$ 控制。同一估计给任一固定有界盒中的质量有界。在 $D-D$ 的任意避开原点的紧域，谱的正性给密度一致有界及等度连续。确实由单调性用半径较小处的积分控制函数值，再由 $M e^{-M d}\le C d^{-1} e^{-M d/2}$ 控制导数。故先截去原点邻域，核在连续函数范数中相对紧；$a_r(x)a_r(y)$ 作为 $D^2$ 上的表弱星趋于零，可先对有限个乘积函数检验。恢复近区的代价至多 $C\nu_r(B_{2\delta})$。这证明 (2)。

于是对 $c_r+p_r\ge\gamma$、$p_r\rightharpoonup^*p$，在这类齐次基线上，任一固定 $h$ 都有
$$
                  A_{r,c_r;p_r}[h]\longrightarrow A_{c+p}^*[h] .
                                                                    \tag{3}
$$
先取 $h=\operatorname{curl}b_0$、$b_0$ 光滑紧支。改权因子由 (2) 可以在概率中把 $p_r$ 换为 $p$，而任意固定 $p$ 可用保持正余量的光滑表逼近。取小 $\xi>0$ 使 $c_r+(1+\xi)p_r\ge\gamma/2$，相同的余量可用于固定极限表及其逼近。由[压强棋盘界](thermal.md#结论)和[大质量压强](asymptotic.md#结论)，改权因子的 $1+\xi$ 次矩一致有界。$K_r(b_0)$ 有全部固定阶矩界，故可用 Hölder。对光滑表在[联合回路极限](crossover.md#结论)上作改权，得到 (3)。有限强度截断时按 Poisson 指数公式，撤截断时用
$$
          e^{-c_r u/2}|e^{-O_{p_r}/2}-1+O_{p_r}/2|
                                     \le C O_{p_r}^2 ,
$$
同样允许前述略高次幂。固定 $p$ 的简单光滑逼近可先用[可测窗的比较 (4)](profile.md#可测窗的近似)。最后对所有 $h$，在真实律由[正质量方差上界](../convex/trace.md#结论)和逐站质量比较，在回路律由 $A_\gamma^*$，两边均有共同的算子上界，故可用稠密延拓。式 (3) 也给各个固定的有限维压缩收敛。

## 由一枚热窗控制有限质量变化

取一份非负光滑紧支 $f\le1$，在 $D$ 上为一。下文的 $c$ 在固定正紧段 $[a,b]$，$c\pm L_\pm f$ 各有共同严格正下界，$L_\pm\ge0$ 固定。对齐次真空及实单位窗 $h$，记 $X=U_r(f)$，在实轴上取两个等质量有限测度
$$
      \mu(E)= A_{r,c}[h]\ \mathbb P_{r,c}(X\in E),\qquad
      \nu(E)= \alpha^{-1}\mathbb E_{r,c}\mathbf1_{\{X\in E\}}R_r(h)^2 .
$$
则 $\nu$ 在随机序上不小于 $\mu$。证明先用有限格，给定半径后，[带整数键与实面字符比较](../guard/half.md#理想模长的乘积序)给面字符的条件平均随各站半径不减。沿任意实面表的零点二阶导数说明该方向的面二阶矩随半径不增。条件于半径仍可作[整数流的精确源变换](../diagonal/matter.md#有限格与极限)，故 $R_r(h)^2$ 的条件期望随半径不减。由[径向 FKG](limit.md#热场的全律)同任意有界连续递增的 $X$ 函数配对即可。取极限及按 $L^2$ 逼近保持此序。

因均值差为 $2D_{r,c}(f)[h]$，对任意 Lipschitz 函数 $F$ 有
$$
              \left|\int F\,d(\nu-\mu)\right|
                 \le2\,\operatorname{Lip}(F)\,D_{r,c}(f)[h] .
$$
用 $\operatorname{Lip}(F)x\pm F(x)$ 递增即可。取 $F(x)=e^{-s x/2}$ 截平于 $[-H,H]$ 外，$s=L_+$ 或 $-L_-$，$H>1$。两端的指数尾积分受 $C e^{-\eta H}$ 控制。确实沿两端点各稍放宽 $s$，总表仍有正余量，故[频带迹页的指数矩 (2)](response.md#有界性与弱收敛)的同一证明给 $\mu,\nu$ 所需指数矩。改权分母用 Jensen 和均值界。于是
$$
   \left| (A_{r,c;s f}-A_{r,c})[h]\right|
        \le C e^{C H} D_{r,c}(f)[h]+C e^{-\eta H} .                 \tag{4}
$$
常数与 $c,r,h$ 无关。此处的条件径向序在有限幅度与一阶导数之间建立联系。

## 频带中的紧性

取任意 $r\downarrow0$ 的序列，$c_r\to c_*>0$，$p_r\rightharpoonup^*p$，满足 (1) 的范围。可在 $c_*$ 附近固定充分小的正紧段 $[a,b]$，使对每个 $c\in[a,b]$ 及所有充分小 $r$，
$$
             \gamma/2\le c-L_-f\le c+p_r\le c+L_+ f ,
$$
例如在 $|c_r-c_*|<\gamma/8$ 时可取 $L_-=c_*- \gamma+\gamma/8$、$L_+=2C$，区间半径不超过 $\gamma/8$。同样可包住 $p$。令
$$
 \begin{aligned}
      B_{r,c}&= A_{r,c;p_r}-A_{r,c},\\
      C_{r,c}&= A_{r,c;-L_- f}-A_{r,c;L_+ f}\succeq0 .
 \end{aligned}
$$
由质量序，$-C_{r,c}\preceq B_{r,c}\preceq C_{r,c}$。取[频带迹公式 (1)](response.md#结论)的任意光滑乘子 $0\le\chi\le1$，令 $Q_l$ 为该页证明中的尾投影。对任意子区间 $I\subset[a,b]$，
$$
      \lim_{l\to\infty}\limsup_{r\to0}
         \int_I\|Q_l\chi C_{r,c}\chi Q_l\|\,dc=0 .                  \tag{5}
$$
由 (4)，对每份单位向量用 $\chi Q_l h$ 作表，右边的 $D$ 可用 $\operatorname{Tr}Q_l\chi D_{r,c}(f)\chi Q_l$ 上界。先固定 $H$，用[迹范数收敛](response.md#结论)和极限尾迹随 $l$ 递减至零，再送 $H$ 大即得。

对交叉块，用 $-C\preceq B\preceq C$ 时
$|(x,By)|\le(x,Cx)^{1/2}(y,Cy)^{1/2}$，由限制到正支撑作合同变换或对 $C+\varepsilon I$ 取极限。故 (5) 控制 $B_{r,c}$ 夹在 $\chi$ 之间的所有尾块，交叉项在积分下至多取一次平方根。有限压缩用 (3)，得
$$
       \int_I \big\|\chi(A_{r,c;p_r}-A_{c+p}^*)\chi\big\|\,dc
                             \longrightarrow0 .                    \tag{6}
$$
这里齐次部分用[全动量极限](../convex/residue.md#结论)，极限差的尾亦可按 (3)、(5) 的下半连续性控制。全程在积分变量中只需几乎处处可微点。任选 $\chi$ 在 $|k|\le L$ 恒等于一。真实算子、自由算子均为非负，前者受 $\gamma/(2r^2)$ 的齐次算子支配，后者受 $A_{\gamma/2}^*$ 支配。由[中心高动量界](ultraviolet.md#结论)在 $|k|>L$ 有
$$
       \|(1-\chi)A_{r,c;p_r}(1-\chi)\|\le C/L ,
$$
因为物理频率为 $k/r$。自由情形同样，交叉块用平方根界，故可在 (6) 删掉两份 $\chi$。

## 回到每一个基线

任取 $\delta>0$ 足够小，在 $c_*$ 左、右各选距它介于 $\delta$ 与 $2\delta$ 的区间。真实的 $A_{r,c_r;p_r}$ 在二次型序中夹在两份相应的区间平均之间。具体地，每个可微点基线 $c$ 可在给定 $c_r$ 聚列上共同抽取，作相同局部改权，两个质量表的序不变。[可微点唯一性](unique.md#结论)使两端的取值与原列无关，故对所有周期聚点亦成立。单侧律取相邻单侧极限，混合作局部改权后仍是各个改权律的混合。

由 (6)，两端平均在算子范数下分别趋于回路算子的两份平均。极限中 $c\mapsto A_{c+p}^*$ 为局部 Lipschitz，因导数权 $u e^{-(cu+O_p)/2}$ 至多 $C_\gamma e^{-\gamma u/8}$。令 $\delta\downarrow0$，即得
$$
                  \|A_{r,c_r;p_r}-A_{c_*+p}^*\|\to0.               \tag{7}
$$

最后说明自由算子本身对 $p_r$ 的连续性。由[占时核](soup.md#连续积分)，
$\int |O_{p_r-p}|^2d\Lambda\to0$。确实 $|x-y|^{-2}$ 在近对角的行积分趋零，远处对乘积表用弱星收敛。故各固定窗有 $A_{c_r+p_r}^*[h]\to A_{c_*+p}^*[h]$，用 $e^{-\gamma u/2}\Phi_{b_h}^2$ 支配。给定频带乘子 $\chi$，这些算子减去各自齐次部分再夹入 $\chi$ 后，均在正负两面受一份固定正迹类算子支配。取强度
$$
        e^{-(au-L_-O_f)/2}-e^{-(au+L_+O_f)/2}
                             \le C e^{-\gamma u/4} O_f .
$$
对应的二次型夹入 $\chi$ 后由[一次插入的迹公式](response.md#自由极限饱和)知为迹类。这给算子范数紧性，再删去 $\chi$ 同上。于是 $A_{c_r+p_r}^*\to A_{c_*+p}^*$ 亦为算子范数收敛。由 $L^\infty(D)$ 有界球的弱星序列紧性，结合 (7) 即证一致的 (1)。
