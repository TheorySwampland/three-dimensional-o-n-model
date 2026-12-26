# 只删横跨割面的桥时，重新选择预测的确切代价

**研究推导，待复核。** 沿用[小相互作用比较](weak.md)的有限零场 XY，图分成 $D,S$。取任意实窗 $w$ 支于 $D$。内部边不变，以 $2t B_{is}$ 接合两侧，$0\le t\le1$。每点有可变平方半径 $q_i\in(0,1]$，各步与各外腿都乘端点半径，记当前复二点为 $F=F_t^q$，实际避开 $S$ 的核为 $M=M_t^q$。固定当前图时置
$$
    R=\min_{h:\operatorname{supp}h\subset S}F(w-h,w-h),\qquad
    h=F_{SS}^{-1}(Fw)_S,\qquad f=w-h .
$$
用零补齐 $h$，故 $F(s,f)=0$ 于 $S$。令 $L_{is}^q(f)$ 为[四点 Gram 核](price.md)在当前图上的版本，保留全部半径因子。

## 从接合到断开

由 $t=1$ 的全一半径开始，沿 $t$ 下降，以 $|dt|$ 为时间。每条割边 $is$ 有强度测度 $2B_{is}\Pi^q_{is}$，按此读取一条当前全图的 $i\to s$ 普通桥，并删去它的时间 $T$，令 $q'=q-T$。$\Pi^q_{is}$ 包含两端半径，总质量 $F(i,s)$。各次选择可以走原割边，也可以经任何其它边到达。割边强度随 $t$ 确定性变化。总速率有界，有限次跳后各坐标仍几乎处处严格正。

每次试删一桥，在同一 $t$ 记 $F'=F_t^{q'}$，$h'$ 是新最优预测，置
$$
       J_{is}(q,t)=
          \int (h-h')^{\mathsf T} F'_{SS}(h-h')\,d\Pi^q_{is}
       =\int |(F'f)_S|^2_{(F'_{SS})^{-1}}\,d\Pi^q_{is}.
$$
记 $q(t)$ 为上述反向过程。则
$$
  \boxed{\quad M_1^{\mathbf1}(w,w)-R_1^{\mathbf1}
      =2\int_0^1\mathbb E\sum_{i\in D,s\in S} B_{is}
                    \big(L_{is}^{q(t)}(f)-J_{is}(q(t),t)\big)\,dt .
       \quad}                                                      \tag{1}
$$
其中 $f$ 也总取当前最优值。与[点剂量的消元](../../non-gaussianity/schur/depletion.md)相比，此式只插入跨割桥，保持各半图内部的边强不变。割边起始耦合可任意大，(1) 没有要求整体相互作用小。

## 恒等式

令 $\mathcal A_{is}$ 为当前试删一桥的生成元，
$$
              \mathcal A_{is} X(q)
                    =\int [X(q-T)-X(q)]\,d\Pi^q_{is}.
$$
先对 $M(w,w)$ 微分。因避开 $S$ 的步列本身不用割边，只有真空比微分，给出
$$
     \partial_{J_{is}} M(w,w)
         =\int_{\omega\cap S=\varnothing}
                    (F_t^{q-T(\omega)}(i,s)-F_t^q(i,s))\,d\Pi_{ww}^q(\omega)
         =\mathcal A_{is} M(w,w).
$$
第二步按[共同时间密度](../../non-gaussianity/interior/damping.md#生成元)对调读取次序。对原始割边系数 $J_{is}$ 求导，半径已含在 $F$ 中。

再对 $R$ 微分，先把当前 $f$ 固定，因最小化的一阶条件，不多出预测系数导数。用[跨边公式 (3)](../kelvin/bond.md#跨一条边的去协方差公式)，对非负方向 $\psi=\delta_i+\delta_s$ 去掉两个单点项，得
$$
     \partial_{J_{is}}F(f,f)
       = \mathcal A_{is}F(f,f)
          +\tfrac12 \langle z_i z_s\bar Z_f^2\rangle_q
       = \mathcal A_{is}F(f,f)-L_{is}^q(f),
$$
此处 $z_i=\sqrt{q_i}e^{\mathrm i\theta_i}$，最后一步用 $F(s,f)=0$。跳后用旧 $f$ 计算与新最小值相差 $(h-h')^{\mathsf T}F'_{SS}(h-h')$，因此
$$
           \partial_{J_{is}}R
                      =\mathcal A_{is}R+J_{is}(q,t)-L_{is}^q(f).
$$

沿反向过程，两条微分式各自的 $\mathcal A$ 项被跳补偿消去。到 $t=0$ 时两图断开，有 $R_0^q=M_0^q(w,w)$，故积分即得 (1)。为说明有界性，先把所有核按单位方向计算，再在端点乘半径。固定有限图上，单位方向协方差在闭半径盒及闭 $t$ 区间上一致正定，因每份角律具有一致正下界。故 $\sqrt q\,h$ 一致有界，$F'(f,f)$ 也一致有界，因 $q'\le q$。二次面函数的最小值及上述积分均可直接取期望。

## 保留下来的平方项

对 $S$ 上任一固定实向量 $a$，还可用
$$
   \mathbb E \,F_0^{q(0)}(w,w)=M_1^{\mathbf1}(w,w),\qquad
   \mathbb E \,F_0^{q(0)}(a,a)=
                       \int_{\omega\cap D=\varnothing} d\Pi_{aa}^{\mathbf1}
$$
直接在两张断开的终图上计算真实避开。对当前图，若选定割边 $is$，在单位半径上[严格下界 (1)](price.md)给
$$
 L_{is}^q(f)\ge
     \eta\,\sqrt{q_iq_s}
           \sum_y q_y\,\langle e^{\mathrm i(\theta_i+\theta_s-2\theta_y)}
                        \rangle_q\, f_y^2 .
$$
这里 $\eta$ 可以依赖当前非零有效边强的上下界。在一组半径和接合参数有统一正下界、度数与基本边强有一致局部界的状态上，可使用相同的 $\eta$。这一项是单次重新投影可用的代价。一般状态下尚未把 (1) 中的 $J_{is}$ 之和压到对应的 $L_{is}$ 之和以内。
