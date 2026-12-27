# 增长实场内的统一高模矩

**研究推导，待复核。** 在[纵向和横向的增长阶数](../harmonic/longitudinal.md)上，用[带边界的比较阵](collar.md)替换随场强增长的常数。这样主实场可以超过四阶定标一个固定幂，高模矩仍按次数有统一幂增益。

## 结论

沿用[可积二荷纪录和大实场](beyond.md#结论)的三维最近邻零场、固定有限 $N\ge3$、偶周期磁化率端点的原温度周期极限及 W。取主特征列 $v$，$K v=v,\ \|v\|_2=1$，令
$$
          \eta^4=1-\langle(Y_v^1)^4\rangle/3,\qquad
          d\mu_h\propto e^{h\cdot Y_v}d\pi,\qquad P=I-vv^\top .
$$
给定 $2<\ell<8/3$，存在 $b,c>0$，适用于 $|h|\le\eta^{-1-b}$。取偶数 $p\ge2$，按[逐胞投影](../harmonic/cell.md#低空间模式与一层内部的符号簇)以相对胞径 $d=p^{-\theta}$ 将每胞投到 $v$ 的限制，记为 $F$，$D_0=I-F$。$\theta>0$ 取固定充分小。若尺度小于格距可逐点投影。对任一色方向 $e$，取单轴列 $Y^e$，有
$$
 \boxed{\begin{aligned}
   \left\|\mathbb E_{\mu_h}(D_0Y^e)^{\otimes p}\right\|_{\rm HS}^2
              &\le (C p^{1-c})^p &&(p\le\eta^{-\ell}),\\
   \left\|\mathbb E_{\mu_h}(P Y^e)^{\otimes p}\right\|_{\rm HS}^2
              &\le (C p)^p &&(p\text{ 任意}).
 \end{aligned}}                                                     \tag{1}
$$
各常数不再含 $|h|\eta$。特别对另一份独立的 $Y'$ 及任意空间收缩 $B$，两层的场、颜色都可不同，在首行范围内有
$$
        \|\langle D_0Y^e,B P(Y')^{e'}\rangle\|_p
                                             \le C p^{1-c/2}
$$
这是对两份矩张量的收缩作 Cauchy。两层都投 $D_0$ 可取 $1-c$。含 $p$ 上限的叙述可放宽到固定倍数，只须开始时稍增 $\ell$。

## 空轴的格盒几何

设 $h$ 在第一轴。先取横向的一根空轴 $Y^e$，记其二点 $T_h$。用
$0<\zeta$ 充分小，使
$$
          \omega=3-\rho/2-\zeta>2,\qquad 2\omega-3>\rho .
$$
在[近对及边界带](collar.md#结论)中取更小的 $\xi<\zeta$，使该页 (4)、(5) 均适用，记比较阵为 $L$。该页取 $a=\eta^{-1},\ T=\eta^{-2}$，给某个 $\beta>0$，在足够小的 $b$ 下有
$$
  \begin{aligned}
     |(T_h-K)(g,g)|&\lesssim\eta^\beta L(|g|,|g|),\\
                T_h(v_B,v_B)&\lesssim r^{6-\rho-\xi}
                          &&(B\text{ 为 }rR\text{ 档盒}).
  \end{aligned}                                                     \tag{2}
$$
另有 $\|T_h\|_{\rm HS}\lesssim1$，由[越过首根 (2)](beyond.md#结论)。

取 $s=1/p$。在独立的第二层同轴读数上给定其它坐标与该轴的绝对值，抽内部 FK 簇。各簇号为独立公平符号。记 $w_C=\sqrt s\,|(Y')^e|\mathbf1_C,\ a_C=v^\top w_C,\ A_{BC}=v_B^\top w_C$。按[空轴几何 (3)](../harmonic/axis.md#一张表的几何界)，有一个可逐次增大的随机常数 $U_*$，其任意固定倍 $p$ 阶范数有界，使
$$
 \begin{aligned}
       &\sum_{a_C\ge s}a_C+s^{-1}\sum_{a_C<s}a_C^2\le U_*,
                   \qquad \sum_C A_{BC}^2\le U_* r^{2\omega},\\
       &\sum_C b_C A_{BC}\le U_* r^\omega
                  \quad(0\le b_C\le1,\ s\sum b_C^2\le U_*).
 \end{aligned}                                                      \tag{3}
$$
具体在该处的 $\log\cosh$ 估计里，只用整窗及各格盒窗，将分母 $\kappa_{v_B}$ 换为 $r^{3-(\rho+\xi)/2}$。由空轴单窗次高斯性和 (2)，$s$ 乘指数矩的对数仍有数值上界。取 $r^{-\zeta/2}$ 档的共同随机上界，按 $O(r^{-3})$ 盒求和，得 (3)，因为 $\xi/2+\zeta/2\le\zeta$。这里只需考虑足够大的 $p$，固定小的 $p$ 直接按下文的全次数界。

## 两种非负列

以 $W$ 表 $a_C<s$ 的列 $w_C$ 组成的矩阵。令
$$
   E=I+F,\qquad
   \mathcal K_d=\sum_r r^{-\rho}\min(1,d^2/r^2) U_r,\qquad
   l(g)=L(Eg,Eg),\qquad
   H(g)=T_h(D_0g,D_0g)+s^\alpha l(g).
$$
$U_r$ 是[格盒阵](collar.md#结论)，$\alpha>0$ 固定充分小。按[双差分](../duplicate/shell.md#盒质量与算子范数)有 $|D_0 K D_0|\lesssim\mathcal K_d$，模逐项取。由 (2)，因为 $\eta^\beta\le s^{\beta/\ell}$，对 $g\ge0$，
$$
                    H(g)\lesssim
                 \mathcal K_d(g,g)+(s^{\beta/\ell}+s^\alpha) l(g).
                                                                    \tag{4}
$$

当 $g$ 是任意一组大簇列的和，或 $g=W z/\sqrt s$、$z\ge0,\|z\|_2=1$ 时，均有 $U_r(g,g)\le U_* r^\omega$，由 (3) 与[大簇和小簇的行和](../harmonic/axis.md#两种列的二次型)。因而 $l(g)\lesssim U_*$，用[带边界权的 (4)](collar.md#带边界权的空间列)，并且 $\mathcal K_d(g,g)\lesssim U_* d^{\omega-\rho}$。故 (4) 右端至多为 $U_* s^{c_1}$，某个固定 $c_1>0$。定义
$$
        \Gamma=C W^\top
               \big[\mathcal K_d+(s^{\beta/\ell}+s^\alpha)E L E\big] W .
$$
它半正定、逐项非负，且
$$
     H(W z)\le z^\top\Gamma z\quad(z\ge0),\qquad
       \|\Gamma\|_{\rm op}\lesssim U_* s^{1+c_1},\qquad
          \operatorname{tr}\Gamma\lesssim U_*s^\kappa .            \tag{5}
$$
确实算子范数只须测试非负列，迹用[带边界权的 (5)](collar.md#带边界权的空间列)及 $\mathcal K_d\le L$ 的逐项比较。这里 $(3)$ 在小簇上可用 $h=s$ 作为所引估计的总质量参数。

## 磁窗大矩

对任意非负列 $g$ 及 $k$ 为 $p$ 的固定正整数倍，有
$$
        \mathbb E_{\mu_h}\langle Y^e,D_0 g\rangle^{2k}
                     \le (2k)!\big(C H(g)/k\big)^k .               \tag{6}
$$
略去零列。取 $Z=\langle Y^e,Fg\rangle/\sqrt{l(g)}$ 及
$U=\langle Y^e,g\rangle/\sqrt{l(g)}$。由 (2) 两者方差一致有界，因为 $L$ 逐项非负。又
$$
       Fg \lesssim d^{-3}(v^\top g)v,\qquad
              v^\top g\lesssim\sqrt{l(g)} .
$$
横向主窗的四阶亏损至多 $\eta^4$，因为在相同窗上加横场，恰把零场乘积中 $|h|^2$ 换成 $|h|^2+u^2$，归一后的倒根参数只减小。由[非负子窗比较](../harmonic/cell.md#扣掉每胞的局部投影)，$Z$ 的负四阶累积量至多 $C e_0^4$，$e_0=C\eta d^{-3}$。

对[反正切差商 (1)](../onset/arctan.md#有号实场)选 $\epsilon>0$ 充分小，再取 $\theta,\alpha>0$ 充分小，使
$$
  (1/\ell-3\theta)(4/3-\epsilon)>(1+\alpha)/2,\qquad
                    (1/\ell-3\theta)\epsilon/2>\alpha .
$$
可取正是因为 $\ell<8/3$。由 $e_0\lesssim s^{1/\ell-3\theta}$，
$\sqrt{k l(g)/H(g)}\lesssim s^{-(1+\alpha)/2}\lesssim e_0^{-4/3+\epsilon}$。用这个强度及其相反数乘 $U-Z$，二阶主项和所引估计的余量均为 $O(k)$。提取 $\cosh$ 的 $2k$ 次项就得 (6)。

现在按[空轴的矩与符号](../harmonic/axis.md#矩与符号)合并。大簇按符号分正负，其列和经 (6) 及 (4) 可按 $s^{c_1/2}$ 控制乘 $\sqrt s$ 后的内积矩范数。小簇将 (5)、(6) 代入[非负极化 (4)](../harmonic/aggregate.md#从正组合恢复全部平方)，得
$$
   \left\|\sum_{C\text{ 小}}\langle Y^e,D_0 w_C\rangle^2
                           \right\|_{L^k(\mu_h)}
            \lesssim \operatorname{tr}\Gamma+k\|\Gamma\|_{\rm op}
            \lesssim U_* s^{\min(c_1,\kappa)} .
$$
再取独立簇号的 $2k$ 阶矩，付平方和开根乘 $C\sqrt k$。由于 $s k$ 有界，合计两类得 (1) 的空轴结论。同样允许阶数放大固定倍，胞径不变。

## 回到纵轴

[实场超过首根 (2)](beyond.md#结论)及其换中心估计给某个 $\beta'>0$，使
$$
    \|T_h\|_{\rm HS}\lesssim1,\qquad
       \|T_h-C_h\|_{\rm HS}
         +\|\mathbb E_{\mu_h}Y^1-|h|v\|_2\lesssim\eta^{\beta'} .
$$
$C_h$ 是纵向协方差。可按需缩小场宽的 $b>0$，取场轴指向第一轴。令 $z=(Y^1+\mathrm i Y^2)/\sqrt2$。于是[纵向的复角估计 (4)](../harmonic/longitudinal.md#同号与异号的区别)在 $r_0=\eta^{-\beta'/4}$ 上原样成立，即
$$
    V(w)=\frac{w z-w^{-1}\bar z}{\mathrm i\sqrt2},\qquad
        \left\|\mathbb E_{\mu_h}(P V(w))^{\otimes p}\right\|_{\rm HS}
                           \le(C\sqrt p)^p
               \quad(1/r_0\le |w|\le r_0).
$$
那里只用 $T_h+(r_0^2+r_0^{-2})(T_h-C_h)$ 的平方和开根及 $r_0\|P\mathbb E_{\mu_h}Y^1\|_2$ 有界。特别得到所有阶的第二式。

在单位圆短弧 $|\arg w|\le\eta^2$ 上，按[短弧换场](../harmonic/longitudinal.md#在短弧上改变实场)去掉 $V(w)$ 方向的分量。场差至多 $\eta^{1-b}$，因此相对密度的二阶范数有界。改后的场仍在原范围。用 Cauchy 和空轴两倍阶数的结论，在短弧上得到首式。最后用[环域内的插值](../harmonic/longitudinal.md#环域内的插值)恢复整个单位圆，因 $\log r_0$ 和短弧长度倒数的对数可比，损失仅为固定正幂。由此证 (1)。
