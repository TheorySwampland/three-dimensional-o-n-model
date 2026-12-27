# 两层荷比都小时的微观高荷传递

**研究推导，待复核。** 取[任意远腿与真二荷](lineage.md#结论)的三维最近邻零场球面，$N=3,4$，偶周期磁化率端点原温度周期极限 $\pi$，W，$r\ll s$。外端 $s$ 为宽纪录，内端 $r$ 为可积二荷纪录，内核有向外正则半径。用该页的平滑轴盒 $w_s$、内窗 $u_0$、$V=\sqrt{g_r}z_{w_s}/G(0,w_s)$、$\lambda_j=\pi[V^j\bar S(u_0)^j]/j!$。置
$$
                    d=d_r=b_r/g_r,\qquad \theta=d_s/d_r .
$$
本页保留 $\theta^{j-1}$，因而补上[微观荷与远端的共同回归 (3)](../blocktilt/pairwise.md#结论)在 $\theta\to0$ 时直接取极限所丢的一档。

## 结论

沿子列取内外[微观荷系数](../blocktilt/monomial.md#分离公式) $a_p^{\rm in},a_p^{\rm out}$。则
$$
    \boxed{\qquad
          \lambda_2/\theta\to1,\qquad
          a_p^{\rm out}=
               \left(\lim\lambda_p/\theta^{p-1}\right)a_p^{\rm in}
                           \qquad(p\ge1).
             \qquad}                                               \tag{1}
$$
各比值有界，允许取进一步子列。特别在 $\theta\to0$ 时，
$$
                a_p^{\rm out}\le
                        \frac{p}{2^{p-1}}\, a_p^{\rm in}
                                      \qquad(p\ge2).                \tag{2}
$$
若有无穷多个可积二荷纪录且[共同宽纪录极限](../blocktilt/floor.md#结论)为零，则在**一切宽纪录**上
$$
                         a_p=0\qquad(p\ge3).                        \tag{3}
$$
这里只说明 $g_s^{p/2}d_s^{p-1}$ 这一单位的系数消失，未将其等同于微观高荷本身为零。

为证首式，在[真实二荷公式](lineage.md#结论)取一枚 $B_i$ 和两枚弱腿。则
$\pi[V^2\bar S_i^2]/(2\alpha d\lambda_2)\to1$ 依内位置测度，$\alpha=1/\sqrt2$。由外尺度[微观荷公式](../blocktilt/pairwise.md#两端的系数)，同一分子除以 $2\alpha d_s$ 一致趋一。故 $\lambda_2/\theta\to1$。其余比值的上界来自[同号导数比](layer.md#一步只需普通磁腿)及固定反号源的对数凹性。具体地由负实根乘积的 Newton 不等式，$\lambda_p\le \lambda_2^{p-1}\lambda_1^{2-p}$，$\lambda_1\to1$。若 $\theta\to0$，再用[最大原子的上界 (2)](interpolate.md#同一对窗的无碰撞概率)，$\limsup\lambda_p/\theta^{p-1}\le p/2^{p-1}$。若 $\theta$ 有正下界，(1) 已由所引共同回归给出，下文只处理 $\theta\to0$。

## 两个小量可以同时提取

记 $X=-\mathrm i V,\ Y=-\mathrm i\bar S_i$，$i/r$ 在内端固定紧盒。取与它有正距坐标面间隙的固定测试区域，可为有限并。令 $U$ 为[两轴磁列](cloud.md#结论)，协方差 $A$。对 $p,q\ge1$ 置
$$
              F_{p,q}=\frac{X^pY^q}{\theta^{p-1}d^{q-1}} .
$$
某侧没有腿时，删掉该侧的分母。对任意固定 $p,q$，初始 Wick 张量在全部固定阶都有界，并有[共同实位移 (1)](translate.md#结论)的几何尾。

只须核对有限阶方向值。取非负测试 $u,f$，$r^3\sum_i(u_i^2+f_i^2)\lesssim1$，置
$$
                H=V+\theta S(u),\qquad
                J=\bar S_i+d\bar S(f).
$$
则
$$
                \pi[HJ]\asymp1,\qquad
                \pi[H^2J^2]\lesssim\theta d .                      \tag{4}
$$
首式由各行及内核算子界。次式中两枚 $V$ 接一枚真二荷时付 $O(d_s)=O(\theta d)$，接两枚普通负腿时只付 $O(\theta)$，后者允许一枚在 $i$；用[两团上界](../onset/pin.md#结论)。两枚 $\bar S_i$ 接一近一远或两枚普通正腿时只付 $O(d)$，见[微观根的低阶输入](../blocktilt/pairwise.md#带微观根的低阶输入)。其它项都有显式 $\theta d$，用两次普通配对即可。固定非负 $J$ 沿 $H$ 取负实根多项式逼近，故 $\pi[H^nJ^n]/n!$ 对数凹。由 (4)，
$$
                       \pi[H^n J^n]\lesssim_n(\theta d)^{n-1}.
$$
在非负展开中保留 $V^p\bar S_i^q S(u)^{n-p}\bar S(f)^{n-q}$，恰好还余 $\theta^{p-1}d^{q-1}$。按实测试的正负部分拆分即可控制所有方向，Wick 扣除用普通算子界。一侧为空时用[弱磁幂自身单位 (1)](weakpower.md#任意弱远磁幂在自身单位下的整张平方和)和[单根真实高荷](../blocktilt/degree.md#磁阶及整个张量)。于是共同位移可用。此论证只在初始时用 (4)。

## 两枚对两枚

先取
$$
            F=X^2/\lambda_2,\qquad B=Y^2/(\alpha d).
$$
对 $FB$，证明其全部磁 Wick 张量在典型内位置上按 $X^2Y^2$ 的高斯式强逼近。参考用实际两行、原自配零和原互配 $-c=-G(i,w_s)/G(0,w_s)\to-1$。以下典型位置的选法同[弱腿及真二荷](../blocktilt/residue.md#需要的初始信息)，即从任一正底比例的违例集内仍能选到，测试区域取同侧可数多有理盒及其有限并。真子词的强逼近都成立。$F$ 用[弱磁幂 (1)](weakpower.md)，$FY$ 再多留一个普通槽，固定它后补回与其余槽的普通行。$B,XB$ 分别用[真二荷的强逼近](../blocktilt/projector.md#带外点的-wick-系数)与[一次弱腿](../blocktilt/stiff.md#结论)。$XB$ 对远点混合的适用性见[对两处独立平移](../blocktilt/pairwise.md#对两处独立平移)。其余只需普通单腿。全表自身有界由 (4) 后的结论及 $\lambda_2/\theta\to1$。特别，所有步骤不需要把 $F$ 以 $\theta^{-1}$ 的绝对费用估算。

采用[唯一二次余项](../blocktilt/residue.md#最高偏差与二次项)中 (2)、(4)、(7)、(8) 的逐步报告计算。为清楚起见，令 $\xi,\eta$ 表实际记录下两根外腿的**参考**均值，$x=\xi+x_1(w), y=\eta+y_1(w)$ 是用实测试 $w$ 移动后的均值。末尾的两根参考自配写作 $-\delta_1,-\delta_2$，互配 $-c$。以普通磁场的参考均值及协方差作 Wick 排序，令 $\Delta(w)$ 为 $FB$ 的生成式减去 $X^2Y^2$ 参考式。对于按该文选择、保持全部指定方向四次偏差为零的记录，每个系数极限都满足
$$
 \begin{aligned}
  (xy-c)\Delta&\le
              c[(x^2+\delta_1)(y^2+\delta_2)-2cxy+2c^2],\\
                 \Delta&=\sigma xy+Lx+My+C,\qquad \sigma\le c .
 \end{aligned}                                                       \tag{5}
$$
这些式子只用上段所列的子词和全表有界性，适用于此处同一份正远窗。初始四次偏差由总荷反号为零，下一步的同一结论依概率成立。由[切断互配后的恒等式 (10)](../blocktilt/residue.md#令互配消失)，初始有
$$
                 2\lim\tfrac12\pi[FB]-2+\sigma_0=0 .
$$
这里等式只需按所选位置有 $\pi[FB]$ 极限，不用该文的外腿平移论证。由本页首段，$\sigma_0=0$。此时不论 $\theta,d$ 是否同时趋零。为得到整张平方和，仍须控制各步选择中 $\sigma$ 可能转负的代价。

## 二次系数带一个均值代价

沿[切断一处的球表](../blocktilt/sever.md#允许均值随记录选择)取固定球数 $m$，允许先在原测试盒用一份小的满秩报告。按[先后次序](../forecast/screen.md#先后次序)，末端 $|c|\le c_m$，$c_m\to0$，两根自配一致有界。这里先固定报告再取格距极限，$c_m$ 取相应上极限的正上界。末端 (5) 给
$$
                    |\Delta(0)|
                \le C_* (2c_m-\sigma)(1+\xi^2+\eta^2).              \tag{6}
$$
确实取 $(x,y)$ 为四组 $(\pm1,\pm1)$，第一式给 $\sigma\pm L\pm M\pm C$ 的四个上界 $O(c_m)$，其中三种符号列是互相正交的零和列。故 $|L|+|M|+|C|\lesssim c_m-\sigma+O(c_m)$；又 $\sigma\le c_m$，代回即得 (6)。$C_*$ 与球数无关。

在各步取两根确定的对偶测试列 $u,v$，$x_1(u)=y_1(v)=1$，$x_1(v)=y_1(u)=0$，从末步逐次回拉。它们在每个固定球表下有界。可直接在初步选定再逐步用逆矩阵向后送，因报告行变换可逆。置
$$
   \widehat\sigma=\partial_u\partial_v\Delta(0),\qquad
   H_t=1+\xi^2+\eta^2+
           \operatorname{tr}(C_{{\rm ext},t}-C_{{\rm ext},{\rm end}}),
$$
$C_{\rm ext}$ 是两外腿的当前双线性协方差矩阵，差为未来均值增量的协方差。令 $\Lambda$ 为一步有号配分比，撇号为下一步。则
$$
             \mathbb E[\Lambda\,\widehat\sigma' H_{t'}]
                           =\widehat\sigma H_t+o(1).                \tag{7}
$$
确实以新标准高斯写均值增量，$H_{t'}$ 的常数 Hermite 项为 $H_t$，其余只到二阶。将它们乘回 $\Lambda\widehat\sigma'$，用[一步 Hermite 恒等式 (1)](../forecast/signal.md#恒等式)，只出现初端二、三、四阶偏差作用于对偶列及由两根增量行和回归矩阵给出的确定列。三、四阶在 (5) 的极限中为零。参考系数先不乘 $\Lambda$ 作恒等计算，再用 $\Lambda\to1$ 的二阶收敛补回，误差趋零。各步所需的确定列和有限次插值方向可预先加入，逐次保持四次偏差消失即可。(7) 的乘积有一致的 $3/2$ 阶矩，由乘 $\Lambda$ 后的二阶界及增量的固定高矩得到。

若原始任一阶的整张误差不趋零，按[小报告检测 (4)–(5)](../forecast/select.md#由某一阶张量检测零阶误差)，检测步有
$$
                  \mathbb E|\Lambda\Delta'(0)|\ge c_*>0 .
$$
下界只看原测试区。报告强度可在预留球表以前选得足够小，预留坐标不改变此步检测。由 (7)、$\sigma_0=0$ 和初始 $H_0$ 的统一界，检测后乘 $\Lambda$ 的
$$
                  |\Delta'(0)|+C_*(\widehat\sigma'-2c_m)H_{t'}
$$
有正的均值下界，只须取球数充分大。可在正底概率上保留这份下界的一半，要求 $\Lambda\to1$，同时保留子词收敛、全表各固定阶有界及指定方向四次偏差消失。这里的概率正底只需逐个球数成立，因为所选量在固定球表下有 $3/2$ 阶界。固定此时 $\Delta'(0)$ 的符号，以后用其有号值代替绝对值。按[一步选取](../forecast/select.md#一步选取)和 (7)，继续保留同一和的严格正下界到末端，矛盾于 (6)。由此 $FB$ 的强逼近得证。

## 更高的微观荷

记 $\ell_p=\lim\lambda_p/\theta^{p-1}$，$p\ge1$，$\ell_1=\ell_2=1$。对 $F_{p,q}$ 的参考取 $\ell_p a_q^{\rm in}$ 乘 $X^p Y^q$ 的高斯缩并，空侧系数取一。单侧、各有一枚及 $(2,2)$ 已知。若 $q=1$，由[弱磁幂 (1)](weakpower.md)多留一个普通槽，在典型位置成立；若 $p=1$，用[共同回归 (2)](../blocktilt/pairwise.md#结论)。凡 $p,q\ge2$ 且至少一者大于二，可按总次数归纳，逐次选择所有真子表同时成立的典型位置。使用[对两处独立平移](../blocktilt/pairwise.md#对两处独立平移)，改为插入
$$
                 \frac{(\theta s_1+X)^p}{\theta^{p-1}}\,
                 \frac{(d s_2+Y)^q}{d^{q-1}} .
$$
全表初始界已由 (4) 验证，所有真子表都按各自剩余次数的单位，故展开时只需对空侧乘 $\theta$ 或 $d$。切断后的两变量最高次数分别是 $p-1$ 和 $q-\mathbf1_{\{\lim d=0\}}$，都至少一且至少一个达到二。相应的首项联合系数在给定实均值上不恒零，因为两份一次系数为一。于是[切断常数项的刚性](../blocktilt/sever.md#多项式)及其后的均值代价证明照用，得到所有阶的强逼近。取 $q=p$ 的零阶，比较外尺度的[微观根](../blocktilt/pairwise.md#两端的系数)，两边同用 $\theta^{p-1}d^{p-1}=d_s^{p-1}$，得到 (1)。

最后说明 (3)。从无穷多个可积纪录可选一列仍可积且内核有向外正则半径。按[内侧选取](../blocktilt/inside.md#内侧再取一份纪录)把新的纪录指数取在旧指数与 $3/2$ 之间即可，在调用宽纪录结论时再放大到 $3/2$ 以上。对给定 $p\ge3$，取这列中 $a_p$ 的上极限。若它为正，可在同一达到上极限的列上依次选两端，令 $d_s/d_r\to0$，因宽纪录上 $d_R\to0$。由 (2) 与 $p/2^{p-1}<1$ 矛盾。再对任意宽纪录外列选择这份内列增长得足够慢，仍有 $r\ll s,\ d_s/d_r\to0$，用 (2) 即得 (3)。
