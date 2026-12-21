# 齐次弱场下磁化与角流的全部尺度

取三维最近邻铁磁单位球面模型，固定整数 $N\ge2$ 及 $\beta>0$。要求此温度有正的最大磁化 $m$。给定单位向量 $e$，在作用中加 $h\sum_x e\cdot s_x$。按[支撑面](face.md)取 $h>0$ 下唯一平移不变 Gibbs 态 $\nu_h$，$\nu_0$ 取磁化为 $me$ 的零场平移遍历态。记 $M(h)e=\nu_h s_0$。以下为研究证明，待复核。

沿用[零场刚度张量](stiffness.md)的约定。$A$ 是单个横向坐标的牛顿核系数，置
$$
      \rho=m^2/A,\qquad \lambda=m/\rho=A/m,\qquad
      P_e=I-ee^{\mathsf T}.
$$
$T,S$ 为自旋空间任意实反对称矩阵，正格边 $b=(x,x+\mathbf e_i)$ 上
$$
       j_b^T=\beta(Ts_x)\cdot s_{x+\mathbf e_i},\qquad
       c_h(T,S)=\frac\beta2\nu_h\!\left[
          (Ts_x)\cdot(Ss_{x+\mathbf e_i})+
          (Ss_x)\cdot(Ts_{x+\mathbf e_i})\right].
$$
角流均值为零。写 $C_h$ 为中心化自旋协方差，空间边的相位曲率为
$\mathcal K^{T,S}_h=c_h(T,S)I-\nu_h(j^T\otimes j^S)$。频率 $k$ 使用弧度，边的位置取中点。

## 联合低频公式

令 $h\ge0$，在 $h+|k|^2\to0$ 且 $h+|k|^2>0$ 时有
$$
 \boxed{\begin{aligned}
  \widehat C_h(k)
     &=\frac{A P_e}{|k|^2+\lambda h}
                             +o\big((|k|^2+h)^{-1}\big),\\
  \widehat{\mathcal K}^{T,S}_h(k)
     &=\rho(Te\cdot Se)\left(I-\frac{kk^{\mathsf T}}{|k|^2+\lambda h}\right)
                             +o(1).
 \end{aligned}}                                                     \tag{1}
$$
取谱的连续代表，误差对场强与频率的相对大小没有限制。特别地，先取非零小频率再去场和先取零频再去场，在含磁化轴的转动上有不同的纵向空间响应。

取任意实尺度 $R\to\infty$、$h=h_R\to0$，令 $a_R=R^2h$。用实 Schwartz 测试定义
$$
  \Psi_R(f)=R^{-5/2}\sum_x f(x/R)(s_x-M(h)e),\qquad
  J_R^T(u)=R^{-3/2}\sum_{x,i}u_i((x+\mathbf e_i/2)/R)j^T_{(x,x+\mathbf e_i)} .
$$
有如下联合收敛，包括强 Schwartz 对偶上的依律收敛和全部混合矩收敛。

* 若 $a_R\to a\in[0,\infty)$，则
$$
 \boxed{\begin{aligned}
       \Psi_R&\ \Longrightarrow\ \Phi, &
       \operatorname{Cov}(\Phi)&=A P_e(-\Delta+\lambda a)^{-1},\\
       J_R^T(u)&\ \Longrightarrow\
             \frac mA\,\Phi_{Te}(-\operatorname{div}u)+W^T(u).
 \end{aligned}}                                                     \tag{2}
$$
这里 $\Phi$ 为中心高斯场，$\Phi_v=v\cdot\Phi$。$W$ 是与 $\Phi$ 独立的中心高斯白噪声族，
$$
    \mathbb E W^T(u)W^S(v)
           =[c_0(T,S)-\rho(Te\cdot Se)]\, (u,v)_{L^2} .
                                                                    \tag{3}
$$
* 若 $a_R\to\infty$，则
$$
 \boxed{\qquad
        (\sqrt{a_R}\Psi_R,J_R)\ \Longrightarrow\ (V,W),
          \qquad \operatorname{Cov}(V)=m P_e I_{\rm space}.
       \qquad}                                                      \tag{4}
$$
$V$ 为与 (3) 中的 $W$ 独立的中心高斯白噪声，$I_{\rm space}$ 为标量 $L^2$ 上的恒等算子。此时原归一化的 $\Psi_R$ 趋零。

这里允许稳定子方向 $Te=0$。只处理齐次场，(2) 中 $a=0$ 允许正场随尺度下降任意快。关键是分别沿一根轴读出磁谱、沿与边垂直的一根轴读出角流谱，再由空间旋转和变分确定剩余分量。全程无需对不同 $h$ 的角流协方差作算子比较。

## 一　谱的局部紧性

下文 $X_x=e\cdot s_x$，$Y_x$ 为固定单位横向坐标。记
$$
        K_h(x)=\nu_h(Y_0 Y_x),\qquad L_h(x)=\operatorname{Cov}_{\nu_h}(X_0,X_x).
$$
由对称性，$\widehat C_h=P_e\widehat K_h+ee^{\mathsf T}\widehat L_h$。对 $h>0$，
$$
          |L_h(x)|\le K_h(x),\qquad h\sum_x K_h(x)=M(h).
$$
见[实场比较](real-wick.md#被标记的一条路)及[正场行和](warm.md#正场的二阶矩上界)。在每个固定正场，$K_h$ 有指数尾。按[纯性与反射](glue.md)，各态平移混合，有立方对称及坐标整面、半整面与面对角面反射正。故由[最大相关 (1)](maximal.md)有 $|C_h(x)|\le C/(1+|x|)$，常数对 $h$ 一致。

对角流用以 $e$ 为首轴的正交基。不同基本旋转平面在独立横轴反号下有不同字符，故所有交叉二点为零。对每一基本平面，给定平面外投影，角部分是非负耦合的圆周模型，场在同一方向或为零。[角流指数界 (3)](ordered-current.md#空间谱)及 $0\preceq\mathcal K_h\preceq\beta I$ 都成立。固定 $h>0$ 时，展开流的两端乘积，选该平面内一根横轴 $Y$。给定除 $Y$ 外全部投影后，$Y$ 的符号条件二点非负，故流间协方差的模至多 $\beta^2$ 乘四对端点的 $K_h$ 之和。此步可先在有限自由盒进行。故各谱在正场下连续。

令 $B_h$ 分别表示 $K_h,L_h$ 及一个基本平面的曲率矩阵元，指数 $d$ 依次取 $1,1,3$。对 $|x|\asymp r$，在每个固定小锥内有一组格基 $v$ 使
$$
       |\Delta_v^l B_h(x)|\le C_l r^{-d-l},\qquad
       |\partial_k^\alpha\widehat B_h(k)|
              \le C_\alpha |k|^{d-3-|\alpha|}\quad(0<|k|\le1).
                                                                    \tag{5}
$$
对曲率见[两端紧性 (3)–(5)](../infrared/stiffness.md#两端紧性)。对自旋，取最大坐标方向和它与另两方向的有符号和作格基。对法向间隔 $\asymp r$ 的两点把 $l$ 次差分放在中间的正反射平移上，其范数至多 $C_l r^{-l}$，两端还各剩 $\asymp r$ 的反射间隔，相乘的范数用 $C/r$。这给第一式。对任意导数在光滑二进壳上求和，壳贡献由
$C_{b,\alpha}r^{3-d+|\alpha|}(1+r|k|)^{-b}$
控制，用格基中振荡最大的方向作 $b$ 次分部。曲率在 $\alpha=0$ 时直接取算子界。自旋在频率原点无原子，由混合即得。这样公式也确定了全部谱密度。

由此 $\widehat B_h$ 在固定非零小频率处随 $h\to0$ 趋于 $\widehat B_0$。而 $R^{d-3}\widehat B_h(k/R)$ 在离零紧集上光滑相对紧，极限给出完整的 Fourier 分布极限。这里自旋用 $C|k|^{-2}$、曲率用常数作局部支配，基本频率盒以外的重复周期对 Schwartz 测试消失。等价地，每个极限在位置空间离零时都是 $R^d B_h(\lfloor Rx\rfloor)$ 的局部一致极限，任一固定次数的差分乘上相应的 $R$ 幂也收敛到导数。确实，格基差分给等度连续，先以分部求和识别任一纯方向差分，再依次取其它方向时可用下述插值。对锥内紧支截断的格点函数，各阶纯方向差分在缩放后的二次范数下一致有界。格基可逆，离散 Fourier 侧用
$$
       \bigg(1+\sum_i R^2|e^{\mathrm i k_i/R}-1|^2\bigg)^l
        \le C_l\bigg(1+\sum_v R^{2l}|e^{\mathrm i k\cdot v/R}-1|^{2l}\bigg)
$$
得到任意混合差分的一致界。再提高 $l$，在基本盒上用 Cauchy 和 $(1+|k|^2)^{-2}$ 可积，得等度连续和所称收敛。

每个自旋谱极限径向，由[中心化二点的空间旋转](covariance.md)。每个曲率极限 $B(k)$ 则满足
$$
              B(U k)=U B(k)U^{\mathsf T},\qquad U\in O(3).
                                                                    \tag{6}
$$
事实上[角流的双镜面论证](../infrared/stiffness.md#去掉第四谐波)直到离对角核旋转协变为止，只用 (5) 的界及实流反射正性。对可能的接触差，将 $U^{\mathsf T}B(U k)U$ 按 $O(3)$ 平均，所得与 $B(k)$ 之差在位置空间支于原点，在频率空间有界，故是常矩阵。立方对称使此常矩阵为标量，且其旋转平均为零，所以它为零。此步不要求正场角流守恒。

## 二　自旋的任意频率

先在 $|k|/\sqrt h$ 有界时看 $h\widehat K_h(k)$。由[位移律 (1)](warm.md)，
$$
         h\widehat K_h(\sqrt h\,q)
                  \longrightarrow \frac{A}{|q|^2+\lambda}
                                                                    \tag{7}
$$
在每个紧集上一致。$h\widehat L_h(\sqrt h\,q)$ 在同样的紧集上一致趋零。事实上 $h\sum L_h(x)\delta_{\sqrt h x}$ 的总变差由位移律乘 $M(h)$ 控制，故紧。由[弱场定理 (1)](weak-profile.md#结论)取常轮廓一及尺度 $h^{-1/2}$，纵向测试二点趋零，故上述测度的每个弱极限为零。这里用两个紧支测试的格点互相关对位移一致逼近连续互相关，再将一份测试趋于单位点质量即可。

对于 $\widehat K_h$ 和 $\widehat L_h$ 中任一项 $f_h$，有
$$
     t^2 f_h(t,0,0)\quad\text{在 }0<t<1\text{ 上不减}.              \tag{8}
$$
沿轴方向用[条件一维谱](../infrared/sharpness/extension.md#条件一维谱)，每一项 Poisson 核乘 $t^2$ 都不减，因为 $2\sin(t/2)/t$ 不增。先在几乎处处的切向频率使用，再以 (5) 的连续性取轴值。由[零场磁窗](transverse.md)和 (5)，$t^2 f_0(t,0,0)$ 在 $t\downarrow0$ 时分别趋于 $A,0$。

若 $t\to0,\ t/\sqrt h\to\infty$，用 (8) 与任意固定小频率比较，再令固定频率降至零，分别得上极限 $A,0$ 的上界。对横向项用 $t\ge b\sqrt h$，(7) 给下极限至少 $A b^2/(b^2+\lambda)$，令 $b\to\infty$。若 $h=0$ 直接用零场结论。由 (5) 的局部紧性及径向性，这也给任意方向的同一极限，证明 (1) 第一式。

## 三　角流的任意频率

先取含 $e$ 的单位基本转动。沿与边垂直的一条轴有
$$
  \rho(h)=\widehat{\mathcal K}_{h,11}(0)
       \le\widehat{\mathcal K}_{h,11}(0,t,0)
       \le\widehat{\mathcal K}_{h,11}(0,t_0,0),\qquad 0<t<t_0<1.
$$
这是[横向频率单调性](../infrared/decay.md#一条直线足够)，第一条等号见[正场的二阶矩](warm.md#正场的二阶矩上界)。由 $\rho(h)\to\rho$ 及先送 $h\to0$ 再送 $t_0\to0$ 的零场公式可知，中项在 $(h,t)\to(0,0)$ 时趋于 $\rho$。若转动固定 $e$，梯度曲率为零，零频曲率也为零，同一论证给中项趋零。故 (6) 已决定所有极限的横向空间本征值。

含 $e$ 的转动在沿边方向的频率则满足
$$
 4\sin^2(t/2)\widehat{\mathcal K}_{h,11}(t,0,0)
          =h M(h)-h^2\widehat K_h(t,0,0).
$$
若 $t^2/h$ 趋于正数或无穷，代入 (1) 第一式及 $M(h)\to m$ 得
$\rho\lambda h/(t^2+\lambda h)+o(1)$。若 $t^2/h\to0$，将右侧写成
$h^2\sum_x(1-\cos(t x_1))K_h(x)$，由[位移二阶矩一致可积](warm.md#足够快的位移尾)，除以 $t^2$ 后与 $\rho(h)$ 之差趋零。$t=0$ 用零频值。固定 $e$ 的转动仍给零。(6) 中本征空间是径向直线及其垂直平面，由以上两根轴和 (5) 的紧性就得到 (1) 的第二式。

因此在 $a_R\to a<\infty$ 时，记
$$
        G_a(x)=\frac{e^{-\sqrt{\lambda a}|x|}}{4\pi|x|}.
$$
对 $x\ne0$，有局部一致的格点公式
$$
 \begin{aligned}
        R C_h(\lfloor R x\rfloor)&\longrightarrow A P_e G_a(x),\\
        R^3\mathcal K^{T,S}_{h,ij}(\lfloor R x\rfloor)
                   &\longrightarrow\rho(Te\cdot Se)\,\partial_i\partial_j G_a(x).
 \end{aligned}                                                       \tag{9}
$$
位移可用起点取整，或作任意固定格步偏移。若 $a_R\to\infty$，以上两个左端都趋零。第一节也给这些极限的各固定阶差分版本，取整的固定格步约定在每次差分中须相同。这些离对角式没有删去 (1) 中的频率常数。

## 四　联合极限

在 $a_R$ 有界时，按照[梯度高斯支配和去掉常数](ergodic.md#一任何平移不变态的高斯支配)，有一致的中心磁窗次高斯矩界。正场的周期梯度支配仍成立，因同一单点因子保留在两半，取局部极限后由遍历性去掉常数。若 $a_R\to\infty$，对有界紧支格点测试 $d$ 考虑
$$
 \log\nu_h\exp\left\{z h\sum_x d(x/R)\cdot(s_x-M(h)e)\right\}.
$$
由[锥管无零点](cone-source.md#实铁磁图)在固定小复圆盘解析，模至多 $C h R^3$，见[弱场压强 (3)](weak-profile.md#一有限区域中的估计)。取 $z$ 为固定实数除以 $\sqrt{hR^3}$，恰是 (4) 的归一化。线性项为零，三阶起的和趋零。对支在任一单位块的模至多一的测试，有统一的小参数指数矩界。流窗在两种情形均有第一节的次高斯界。故可对磁、流各槽取共同子列，所有固定测试的混合矩同时收敛。由单位块界和[强对偶紧性](../os/field.md#一致矩和强对偶选择)可由紧支光滑测试延至 Schwartz 空间。

二点极限由 (1)、Parseval 及格点光滑窗给出。确切地，$a_R$ 有界时，基本盒内的自旋缩放密度由 $C/|k|^2$ 控制。额外乘 $\sqrt{a_R}$ 时的协方差密度由 $h\sum K_h=M(h)$ 控制。流窗用算子界。故 (2) 中 $\Phi$ 的协方差、(4) 中 $V$ 的协方差及两种情形中 $J$ 的自身协方差都已确定。$\Phi$ 的高斯性在 $a>0$ 时由[弱场定理](weak-profile.md)给出，在 $a=0$ 时由[反射零范数与聚簇](ergodic.md#四反射零范数与聚簇给出全部-wick-式)给出。后一论证允许状态随 $R$ 变化，因为每份状态的反射正性和第一节的最大相关常数一致，且所需极限协方差已知是牛顿核。$V$ 的高斯性也由前段解析界给出。

对任意基本转动 $T$，只要 $g$ 光滑紧支，局部变分 $\delta s_x=R^{-1/2}g(x/R)Ts_x$ 给出
$$
 \begin{aligned}
  \lim_{R\to\infty}\mathbb E\!\left[
       (J_R^T(\nabla g)+a_R\Psi_{R,Te}(g))J_R^S(u)\right]
                         &= c_0(T,S)(\nabla g,u),\\
  \lim_{R\to\infty}\mathbb E\!\left[
       (J_R^T(\nabla g)+a_R\Psi_{R,Te}(g))\Psi_{R,v}(f)\right]
                         &=m(v\cdot Te)(g,f).
 \end{aligned}                                                       \tag{10}
$$
这里 $\Psi_{R,v}=v\cdot\Psi_R$。使用格点精确梯度后先作分部积分，再换为 $\nabla g$，误差由流的二阶界消除。场项用 $e\cdot Ts_x=-(Te)\cdot s_x$，$Te$ 在磁化方向上的投影为零。流槽变分中的交换子流均值为零，另一项是 $c_h(T,S)$ 乘梯度配对，具体计算见[稳定子及所有方向](stiffness.md#四稳定子及所有方向)。

当 $a_R\to\infty$，(10) 第一式除以 $\sqrt{a_R}$ 即得横向磁窗与流的交叉项趋零。所有二点现均为白噪声类型。若 $a<\infty$，由 (1) 第二式，无散光滑紧支测试的流与它在分离反射面上的镜像协方差为零。因此[旋度与磁窗的接触项](../lee/ward.md#消去所有高阶流插入)给出混合二点在流槽无旋。具体地，旋度与另一磁槽的二点在分离两侧由反射 Cauchy 消失，故仅支于对角。在两槽施加相反的频率 $b\zeta$ 后，其读数是 $b$ 的多项式。第一槽二阶范数至多 $C(1+|b|)$，第二槽由 $\Phi$ 的谱至多 $C/(1+|b|)$，因此多项式为常数。仅剩无导数的对角项，再取散度即得其系数为零。故由 (10) 第二式和梯度、旋度测试的和在向量 $L^2$ 中稠密，
$$
   \mathbb E[J^T(u)\Phi_v(f)]
          =\frac mA\,\mathbb E[\Phi_{Te}(-\operatorname{div}u)\Phi_v(f)] .
$$
这里先在 $u=\nabla g$ 上用 $(-\Delta+\lambda a)G_a=\delta_0$ 和 $\lambda=A/m$。令
$W^T(u)=J^T(u)-(m/A)\Phi_{Te}(-\operatorname{div}u)$。它与磁窗二阶正交，由 (1) 相减，协方差即为 (3)。

还须排除高阶接触项。可在两个区间统一用[重合组的消去](../infrared/noise.md#按重合点消去累积量)。在有限 $a$ 中用 $W,\Phi$，在无限 $a$ 中用 $W=J,V$。逐项说明该论证的输入。

* 反射正性传到联合极限，$W$ 的梯度修正按空间向量反射，且支撑只读原窗。各阶联合矩平移连续。若一组测试与另一组在空间上有严格的平面间隙，沿法向整体移动一组，矩关于间隙距离解析，由反射平移半群给出。
* 在固定紧集内，各槽的任意固定阶范数至多为测试的 $L^2$ 范数乘常数。流槽用指数界，磁槽用已知高斯律，梯度修正用 $|k|^2/(|k|^2+\lambda a)\le1$。对支撑直径为 $l$ 的光滑测试的乘积与相隔固定正宽的另一半空间中的测试乘积，[小块至半空间 (9)](maximal.md#半空间与有限厚度观测)给协方差至多是两份二阶范数之积乘 $C\sqrt l$。这是对每个固定 $l$ 先由格点传至极限，梯度修正也只读小块。再按已得的各阶范数界放宽至小格内的 $L^2$ 测试，无须对尖锐截断在格上取导数。
* 在任一阶至少三且含 $W$ 的联合累积量中，按互异位置数从多到少归纳。用间隙平移把含 $W$ 的一个重合组放到最左，保持组内各点一起移动。单独一槽由反射零范数消去。两槽同组时按边长 $l$ 的小格切开，只有组内同格项需要保留。将这组与其余槽的矩替换为独立两组的矩，逐项误差至多 $C l^3\sqrt l$，求和趋零。三槽以上同组时仅用 $C l^{3r/2}$，其中 $r$ 为该组大小，求和也趋零。细分与间隙回移正是所引证明的三步，适用于不同的转动标签。

所有纯磁高阶累积量已经消失，各有限族有局部指数矩，因此得到声称的联合高斯律和独立性。特别地，(2) 的白噪声系数只读同一份零场近邻量与同一份 $\rho$，不随正场与观察尺度的比值改变。
