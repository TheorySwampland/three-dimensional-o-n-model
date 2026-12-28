# 磁点与非磁活动的共同原函数

**原格推导，待复核。** C136 用 [C134–135](speed.md#结论) 的上盖窗口，$t=t_i$ 为真实报告时刻，$\ell=\log b$，$\rho=2\gamma$。用 [Ca7](../calibration/common.md#固定坐标) 的点矩坐标 $x_i^\sharp$、磁柱漂移 $f$ 及固定基点矩阵 $\mathcal J$。取物理速度 $V_i=V(t_i)$，$V_{\rm m},V_{\rm x}$ 表两块，$w_i=H_\nu(t_i)+\sigma(t_i)$。令 $D_*=D_*(t_i)$ 为[实际对称的三次矩阵](../extended/codazzi.md#结论)，$e_i=e_{t_i}$ 可取 C134 的任一列。固定精度后允许每步另选细层。$O_\star$ 仍为 $O(d^{\rho+c})$，$c>0$。任给充分小固定 $\epsilon>0$，所用精度可提前选到以下各式成立。

## 一步的两种结论

令 $U$ 是[磁柱原函数 (4)](../arrival/select.md#解析配对给长度)，$N$ 为实主化总重数，$f=0$ 时 $U=0,\ N=1$。定义
$$
    \boxed{\quad
       \mathcal E_i=
          \ell^{-1}U(x_i^\sharp)
             -\tfrac12\langle e_i,D_*(t_i)e_i\rangle
             -\tfrac{4\pi}{3}\mathcal C(e_i,e_i,e_i).
        \quad}                                                       \tag{1}
$$
$\mathcal C$ 为基点实三次张量，双输入时按欧氏内积读向量。取 $\theta_0=\min(1/2,1/N)$。在只知道窗口上盖时，就有
$$
 \boxed{\begin{aligned}
        \mathcal E_{i+1}-\mathcal E_i
                &\ge c_0 w_i^2-C_\epsilon d^{2\rho-2\epsilon},\\
       |\mathcal E_i|+|\mathcal E_{i+1}|
                &\le C_\epsilon(w_i+d^{\rho-\epsilon})^{1+\theta_0}.
 \end{aligned}}                                                      \tag{2}
$$
这里及后文取 $\sigma$ 小于所需的任意固定 $d$ 幂。若还满足
$$
                         |e_i|=d^{\gamma+o(1)},                      \tag{3}
$$
则有更精确的
$$
 \boxed{\begin{aligned}
      \mathcal E_{i+1}-\mathcal E_i
          &=\ell |V_i|^2+o\big((w_i+|e_i|^2)^2\big),\\
      |\mathcal E_i|+|\mathcal E_{i+1}|
          &\le C(w_i+|e_i|^2)^{1+\theta_0}.
 \end{aligned}}                                                      \tag{4}
$$
特别沿任何满足 (3) 且 $w_i\ge c_1|e_i|^2$ 的列，首式有 $c_2 w_i^2$ 下盖。对很小的 $w_i$，本式不保证单步增量为正。

## 先用上盖

由 [真实矩阵和点矩速度](../extended/matrix.md#结论)、[Ca7 (2)](../calibration/common.md#固定坐标) 和 [C135 (1)](speed.md#结论)，有
$$
 \begin{aligned}
      x^\sharp_{i+1}-x^\sharp_i
            &=\ell\mathcal J V_{\rm m}+o(w_i),\\
      e_{i+1}-e_i&=\ell V_{\rm x}+o(w_i)+O_\star,\\
      D_*(t_{i+1})-D_*(t_i)&=-4\pi\ell\,\mathcal C(V_i)+o(w_i),\\
      -P_{\rm x}D_* e_i-2\pi P_{\rm x}\mathcal C(e_i,e_i)
            &=V_{\rm x}+o(w_i+|e_i|^2)+O_\star .
 \end{aligned}                                                       \tag{5}
$$
确实 $P_{\rm hi}V_i=o(w_i)$，$\mathcal R_t\to P_{\rm bot}$，$M_3(t_i)-D_*=O(w_i)$，$e_i=o(1)$。三次列与角速度各按同一实际定标。在 $t_i$ 的固定步内积分矩阵微分式，用 $V(t_i+l)=V_i+o(w_i)$。

在没有 (3) 时有 $|e_i|\le C d^{\gamma-\epsilon/4}$。另有粗式
$$
       F_i:=\ell^{-1}\mathcal J^{-1} f(x_i^\sharp)
                 = V_{\rm m}+o(w_i)+O(d^{\rho-\epsilon}).           \tag{6}
$$
确实 [E211 (2)](../extended/model.md#结论) 和 [实主化比较](../sixshell/divide.md#输入和结论) 给原柱步 $x_{i+1}-x_i=f(x_i)+o(|f(x_i)|)+O(d^{\rho-\epsilon/2})$。由[实际柱变分](../extended/letter.md#冻结公式)，左边为 $\ell\mathcal J V_{\rm m}+o(w_i)$。用 $|x_i^\sharp-x_i|\le C d^{\rho-\epsilon/2}$ 和 $Df(0)=0$，再吸收 $o(|f|)$ 即得。若磁层为空则不需这一式。

## 按实际幅度归一

核实只要 (3) 就可用 [C131 (1)](beta.md#结论)，无需在本时刻另有局部最高矩下界。按 C134 改用 [C114](mark.md#计数和权) 的指示，起层取到 $R=b^k\asymp d^{-\alpha}$。该指示的三次非磁标签 $f_H$ 与 $e_i$ 之差至多 $C d^{2\gamma-20\alpha}$，由 C115 的两枚估计。用同一 $z_v$ 的 $|z_0|$ 定义绝对活动的三次非磁标签 $f_{\rm abs}$，$a=|f_{\rm abs}|$。有
$$
                       a=d^{\gamma+o(1)} .
$$
上界由 [Z87 (2)](../sixshell/activity.md#在单个时刻取高度) 和[全部正底下限](../activation/floor.md#真壁上的小一阶)。下界以 $\max(|f_H|,a)$ 归一，按 $0\le H_0\le 2|z_0|$，$H_0$ 和 $2|z_0|-H_0$ 的极限标签在正底上的每个分量均非负。这里用 [C115 的单枚比较](shell.md#单枚的整份系数) 及 Z87 的正号证明，误差有严格幂，足以相除。若 $a/|f_H|\to0$ 就有两个互负的非零非负向量，矛盾。

于是可以使用 [Z91](../sixshell/unit.md#结论) 中直接从该高度起步的版本，正环带、Ga7 和反向比较都只需上盖窗口及本次 $a=d^{\gamma+o(1)}$。取任意方向极限 $f_{\rm abs}/a\to v_*$，同一页及 [C115](shell.md#换算) 给 $e_i/a\to v_*$。C123–131 对另一份实际剩余权的校准使用同一 $a,v_*$，得到
$$
                F_i+2\pi P_{\rm m}\mathcal C(e_i,e_i)
                            =V_{\rm m}+o(w_i+|e_i|^2).
                                                                    \tag{7}
$$
这次只在二次型内用 $e_i/a\to v_*$，并未在 $D_*e_i$ 内这样替换。每个方向子列都成立，故 (7) 对整列成立。

## 计算原函数的差

按[共同配对的零次值](../taylor/metric.md#全部有限弧上的同一配对)，磁配对为 $G(0)=\mathcal J^{-\mathsf T}\mathcal J^{-1}$。因 $f(x_i^\sharp)=\ell\mathcal J F_i$ 且 $\Delta x_i^\sharp=\ell\mathcal J V_{\rm m}+o(w_i)$，一步原始配对有两份 $\ell$。由原函数沿短线段的积分误差及 $D(Gf)(0)=0$，
$$
            \ell^{-1}\Delta U=\ell\,\langle F_i,V_{\rm m}\rangle+
                                   o\big(w_i(|F_i|+w_i)\big).
$$
写 $T_i=w_i+|e_i|^2+d^{\rho+c}$，将 $c$ 取小于 (5) 中的严格余量。由 (5) 有 $|P_{\rm x}D_*e_i|\le C T_i$，$\Delta e=\ell V_{\rm x}+o(T_i)$。$D_*=o(1)$，三次系数用基点固定张量。展开另两项得到
$$
 \begin{aligned}
   \Delta\left(-\tfrac12\langle e,D_*e\rangle\right)
       &=-\ell\langle V_{\rm x},D_*e_i\rangle
                  +2\pi\ell\,\mathcal C(V_i,e_i,e_i)+o(T_i^2),\\
   \Delta\left(-\tfrac{4\pi}{3}\mathcal C(e,e,e)\right)
       &=-4\pi\ell\,\mathcal C(V_{\rm x},e_i,e_i)+o(T_i^2).
 \end{aligned}
$$
第一行只配 $e$ 的非磁增量，故所用 $D_*e_i$ 一直可以投到非磁部分。两项中 $\mathcal C(V_{\rm x},e_i,e_i)$ 的合系数为 $-2\pi\ell$，$\mathcal C(V_{\rm m},e_i,e_i)$ 的系数为 $+2\pi\ell$。这解释了 (1) 中的 $4\pi/3$。于是 (5)、(7) 给 (4) 首式，改用 (6) 时以 Young 不等式吸收 $Cw_i d^{\rho-\epsilon}$，由 $w_i\asymp |V_i|+\sigma(t_i)$ 得 (2) 首式。

最后由 $|U|\le C |f|^{1+1/N}$，(1) 的绝对值至多
$$
               C\big(|F_i|^{1+1/N}+|e_i|T_i+|e_i|^3\big).
$$
$|e_i|\le T_i^{1/2}$。在第二端可用 (5) 及 $|Df|\le C$ 控制 $f$，且 $|P_{\rm x}D_*(t_{i+1}) e_{i+1}|\le C T_i$ 直接用前一端和两份增量。用 (6) 或 (7) 即得相应的两端上盖。
