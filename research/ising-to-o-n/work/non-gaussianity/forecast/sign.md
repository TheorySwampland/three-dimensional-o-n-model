# Dirichlet 型的异轴符号在牛顿核处改变

**研究推导，待复核。** 取[四个磁势的例子](energy.md#四个磁势)，$G(x)=c_\beta |x|^{\beta-3}$，$1<\beta\le2$，$A(fg;hk)=\mathcal E(G f\,G g,G h\,G k)$。这里区分它在两组非负输入上的符号与[三比一的正性](energy.md#同一份报告上的精确正分解)。

## 结论

* 若 $1<\beta<2$，对每个非零非负光滑紧支窗 $f$，均存在平移 $h=f(\cdot-t)$ 使 $A(ff;hh)<0$。
* 若 $\beta=2$，则对任意四份非负连续紧支窗有 $A(fg;hk)\ge0$。

因此，对三、四分量的真实四阶型，第一种例子被[两块振幅的负关联](../frame/product.md#先换配对方向再作两次-cauchy)排除。该关联在未除亏损时给每份 $A(fg;hk)\ge0$，除以同一个正数并取限不改符号。没有将这条异轴符号作为更高分量的输入。

## 非牛顿幂

以 $\widehat F(\xi)=\int e^{-\mathrm i \xi x}F(x)\,dx$ 记 Fourier 变换，令 $H=(G f)^2$。则 $A(ff;hh)$ 正是非负可积函数
$$
                     W(\xi)=|\xi|^\beta|\widehat H(\xi)|^2
$$
在 $t$ 处的逆变换。可积性来自 $H$ 有有限能量。在原点附近有
$$
  |\widehat H(\xi)|\lesssim
       1+|\log|\xi||+|\xi|^{3-2\beta}\qquad(0<|\xi|<1).
$$
事实上 $\widehat{G f}=|\xi|^{-\beta}\widehat f$ 可积，故只须取它与自身的卷积。两处奇点在 $2|\xi|$ 内的部分经缩放至多为 $C|\xi|^{3-2\beta}$，其余按大于 $2|\xi|$ 的二进圈求和即得。于是 $W(0)=0$ 连续延拓成立，因为 $6-3\beta>0$。

若所有平移都非负，其在 $t=0$ 的严格正值及连续性使
$$
             \int A(ff;f(\cdot-t)\, f(\cdot-t))
                         e^{-|t|^2/R^2}\,dt
$$
在 $R\to\infty$ 时有正下界。但这是 $W$ 在原点的高斯近似单位积分，必趋零，矛盾。只要一次负值即可，这里没有断言每个足够远的平移都为负。

## 一般的无死亡磁谱

同一个反证覆盖[双向回归](../onset/recurrent.md#读两端增长)的非牛顿分支。在这里将例子的 $K$ 换作 $G^{-1}$，只看 $A(fg;hk)=\langle Gf\,Gg,K(Gh\,Gk)\rangle$。令 $F=\widehat G$，即正的 $(|\xi|^2+m^2)^{-1}$ 混合。只需
$$
                  F(\xi)\to\infty,\qquad
                  |\xi|^2 F(\xi)\to0
                          \qquad(\xi\to0).
$$
首式由球积分无界及[磁谱单位](projection.md#频率平均)的逐质量比较给出，第二式由无零质量原子及支配收敛给出。在回归分支 $\beta<2$ 时这两项都有。$\xi$ 远离零处 $F$ 有界，且 $1/F(\xi)\lesssim1+|\xi|^2$，后式只需一段有正质量的有界质量区间。于是原点外的可积性也可直接由光滑窗的变换和卷积得到。

此时 $W=|\widehat H|^2/F$。设 $t=|\xi|$，在卷积 $\widehat H$ 中，$|\eta|\le2t$ 的一份因子至少离自身的奇点 $t/2$，故至多 $C F(\xi)$，另一份在这一区域的积分为 $O(t)$，乘积积分是 $o(\sqrt{F(\xi)})$。给定 $\epsilon>0$，取充分小的 $\delta>0$，在 $2t<|\eta|<\delta$ 的费用至多
$$
        C\int_0^\infty r^2
                    \min\{F(\xi),\epsilon r^{-2}\}^2\,dr
                     \lesssim\epsilon^{3/2}\sqrt{F(\xi)} .
$$
剩下的是 $O_\delta(1)$。故 $W$ 在原点仍连续趋零。一切结论不需精确的幂律。

## 牛顿核

对 $x,y$ 的两份牛顿势，有非负测度混合
$$
 \frac1{|u-x||u-y|}
       =\frac1\pi\int_0^1
           \frac{dt}{\sqrt{t(1-t)}}
          \frac1{|u-z_t|^2+s_t^2},
 \quad z_t=t x+(1-t)y,\qquad s_t=\sqrt{t(1-t)}|x-y|.
$$
在 $1/(\sqrt A\sqrt B)$ 的两个 Gamma 积分中按总积分参数及第一项的比例换元即得。对 $s>0$，
$$
       (-\Delta)^{1/2}\frac1{|u|^2+s^2}
             =2\pi^2\,P_s(u),\qquad
       P_s(u)=\frac{s}{\pi^2(|u|^2+s^2)^2}.
$$
事实上 $P_s$ 是上半空间的调和 Poisson 核，变换为 $e^{-s|\xi|}$，这由调和性、积分一及 $s\downarrow0$ 时的近似单位得到。对 $s$ 从当前值积到无穷即得上一式。$s=0$ 时按分布取点质量。

因此对非负窗 $f,g$，$(-\Delta)^{1/2}(G f\,G g)$ 是非负测度。可以先对两窗位置及 $t$ 作上式的正混合，所得质量有限；对变换除以 $|\xi|$ 后原点局部可积，故和原乘积的分布变换一致。由乘积的能量有限，它也有二阶可积密度。对 $h,k$ 同样，取两份密度的内积就是 $A(fg;hk)$，从而得到非负性。
