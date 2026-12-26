# 有质量的宏观整数荷及实磁背景

**研究推导，待复核。** 用[任意增长荷量的行列式](magnitude.md#结论)和[大荷的无质量格点行列式](../determinant/field.md#结论)。后者的缩放格距在这里取为 $\mu$。保持真实单位电荷复标量和全部整数面扇区。以下每层先在全部周期上送体积，继而各大参数联合改变。

## 参数和结论

$\kappa>0$ 固定，$g\to0,\ \mu\to0,\ \mu\ge c_0 g$。另令 $L\to\infty$，与这些量没有其它相对速率要求。格步站点上取
$$
      \sigma_x=\nu_x+(8\kappa+1)G_*g^2
              =\tfrac12\mu^2 V_{\rm lat}(\mu x/L),\qquad
              0<\gamma\le V_{\rm lat}\le C .
$$
胞常值延拓后的 $V_{\rm lat}$ 在每个紧集上于 $L^1$ 趋向 $V$。令 $\eta>0$ 小于 $\gamma c_0^2/2$，取 $m_x=\sigma_x-\eta g^2$。实际中性点表为 $q=\sum_i n_i\delta_{p_i}$，$n_i$ 整数，点数固定，满足
$$
              \frac{\mu p_i}{L}\to x_i,\qquad
               \frac{n_i}{L^2}\to d_i\ne0 ,
$$
$x_i$ 互异。宏观单位通量场和任意实背景为
$$
         U_i(y)=\frac{d_i(y-x_i)}{4\pi|y-x_i|^3},
         \qquad U=\sum_i U_i,\qquad
        H\in C_c^\infty(\mathbb R^3;\mathbb R^3),\quad
                  \operatorname{div} H=0 .
$$
在原格正向面 $e$ 上，用与对偶键相同的取向，置
$B_e=L^2\int_{(\mu/L)e}H\cdot n\,dS$。
故 $B$ 无散，$B_e=\mu^2(H(\mu e/L)\cdot n+O_H(\mu/L))$。记 $H_m(q;B)$ 为[真实实源配分](magnitude.md#结论)，它在 $B=0$ 恰为裸配分比乘完整 Maxwell 因子的逆。以 $\Delta_n,b[n]$ 为[格点单荷定标](../lattice/fusion.md#逐点常数和全表公式)。用布朗桥代数面积 $\mathfrak a$ 及
$$
    W_t(v)=(2\pi t)^{-3/2} E_0^{\rm br}
                                [1-\cos(2\pi t\,v\cdot\mathfrak a)] .
$$
则
$$
 \boxed{\begin{aligned}
   &\lim L^{-3}
       \left\{-\log H_m(q;B)
             -\sum_i[\Delta_{n_i}\log(1/\mu)+b[n_i]]\right\}\\
      &\quad=\int_0^\infty\!\frac{dt}{t}
          \int_{\mathbb R^3}\!\left[
           e^{-t V(y)/2} W_t(U(y)+H(y))
                      -\mathbf1_{t\le1}\sum_i W_t(U_i(y))\right]dy .
 \end{aligned}}                                                     \tag{1}
$$
允许点表为空。后文[局部密度和真实磁响应](massfield.md)把这个式子改为逐点空间积分，给出相同极限下任意实背景的一次响应。本页使用**固定的正质量下界**，不把它传给无质量热轴。以 GG 物理增量为例，若 $\liminf t_N\epsilon/e^2>0,\ t_N\epsilon^2\to0$，可取 $\mu=\epsilon\sqrt{t_N}$，物理端距在 $L/\sqrt{t_N}$ 尺度，真实质量平方可用 $t_N$ 乘宏观有界正轮廓。反项余量按[线性首项](counterterm.md)在 $\sigma/\mu^2$ 中趋零。

## 两端的误差

$K(v_q)\le C L^2$，因为总荷量是 $O(L^2)$。对 $B$ 有
$$
       \|B\|_\infty\le C_H\mu^2,\qquad
       \#\operatorname{supp}B\le C_H(L/\mu)^3,\qquad
       \|B\|_2^2\le C_H\mu L^3 .
$$
故 $K(B)\le C_H L^2$。由[统一行列式误差 (1)](magnitude.md#结论)，可把 $-\log H_m(q;B)$ 换成 $\mathcal D_\sigma[v_q+B]$，除以 $L^3$ 后误差至多 $C g^\delta$。这一步不要求 $L$ 受格距的任何负幂控制。

记 $A_l^\sigma[u]$ 为行列式的第 $l$ 步根点和，尚未除 $l$，$A_l[u]$ 不计质量。单荷 $A_l[n_i]$ 只用 $v_{n_i\delta_{p_i}}$。取 $t_l=\mu^2 l/3$。按[随荷增长的单荷求和 (2)](../determinant/bridge.md#单荷回路)，(1) 左边在消失误差内为
$$
             \sum_{l\ {\rm 偶}}
                \frac{A_l^\sigma[v_q+B]
                   -\mathbf1_{t_l\le1}\sum_i A_l[n_i]}{l L^3}.
                                                                    \tag{2}
$$
这里单荷的格点误差在除以 $L^3$ 后至多 $C\mu^{2\delta'}$，$\delta'>0$，因 $\sum_i |n_i|^{3/2}=O(L^3)$，格点常数按 $s=\sqrt3/\mu$ 代入。

由[各单荷尾和根点界](../determinant/bridge.md#单荷回路)，$A_l[v_q]\le C L^3$。$B$ 是实无散有限支撑表，可由平方可和势 $a_B$ 的外差分给出。确实取 $R_{\rm b}^*G B$，有限支撑在三维给 Fourier 原点可积的平方范数。于是[闭路面积估计](../gauge/coulomb.md#闭游走的充分条件)给
$$
       A_l[B]\le C\sqrt l\|B\|^2\le C_H L^3\sqrt{t_l}.
$$
$A_l$ 为相位因子减一的平方积分的一半，故增加 $B$ 给 $A_l[v_q]$ 的改变至多 $C_H L^3(t_l^{1/4}+\sqrt{t_l})$。另有
$$
     0\le A_l[v_q+B]-A_l^\sigma[v_q+B]
                       \le C t_l A_l[v_q+B],\qquad
     A_l^\sigma[v_q+B]\le e^{-c_\gamma t_l} A_l[v_q+B].
$$
与[原来短时的根点损失之差 (4)](../determinant/field.md#两端的时间界)合并，(2) 的分子除 $L^3$ 在 $t_l\le1$ 至多 $C t_l^{1/4}$，在 $t_l\ge1$ 至多 $C (1+\sqrt{t_l})e^{-c_\gamma t_l}$，可先删两端。

## 固定时长

取偶数 $l$ 使 $t_l\to t\in(0,\infty)$。由[局部常场计算 (5)](../determinant/field.md#固定时长只见局部常场)，
$$
         \frac{A_l^\sigma[v_q+B]}{2 L^3}
              \longrightarrow
                 \int e^{-t V(y)/2} W_t(U(y)+H(y))\,dy .           \tag{3}
$$
说明质量及额外背景的处理。先取有界连续正轮廓在宏观格点采样。在每份远离 $x_i$ 的紧区域，$\mu^{-2}(v_q+B)$ 的格步值局部趋向 $U+H$，一阶格差分 $O(\mu^3/L)$ 指未除 $\mu^2$ 的场。故在以 $1/\mu$ 为格步单位的任意固定小盒，闭路读取的相位趋于对应常场的有向面积，证明仍用所引的近根实势和两半程比较。盒外路径的概率由闭桥最大位移矩控制。另一方面，取格点 $\mu p/L\to y$ 为根时，路径的宏观直径依概率趋零，因
$\mu\sqrt l/L=O(1/L)$。因此质量因子满足
$$
      \sum_{i<l}\log(1+\sigma_{S_i}/3)
             =\frac{\mu^2}{6}\sum_{i<l}V_{\rm lat}(\mu S_i/L)
                     +O(l\mu^4)
                     \longrightarrow \tfrac12 t V(y) .
$$
在固定宏观紧集上积分时，极限点荷位置是零测集，根点被积函数一致有界。距原点 $M L/\mu$ 以外，$v_q$ 的根点和尾如所引证明，除以 $L^3$ 至多 $C_t/M$。$B$ 只读闭路的局部填面，若路径留在根点的半径 $|p|/3$ 盒内且盒远离支撑，则可在该盒填面，$B$ 的相位为零。其余情形用半程四阶最大位移矩给根点尾。故可放开空间截断。

对一般 $V_{\rm lat}$，先截根及路径在宏观大球内，再将轮廓换成固定正光滑近似的采样。两份乘积差的模至多 $C\mu^2\sum_{i<l}|\Delta V_{\rm lat}(\mu S_i/L)|$。对根求和，用平移和 $p_l(0)=O_t(\mu^3)$，再除 $L^3$，得上界 $C_t\|\Delta V_{\rm lat}\|_1$，这里取扩大球内胞常值的 $L^1$。先以局部收敛，后以光滑逼近放开，得 (3)。单荷项按所引原式的无质量计算。偶长度格的 $2/l$ 正是时长网距除以 $t_l$，(2) 的两端已有可积上界，遂得 (1)。
