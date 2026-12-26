# 给实际得分的每个数据方向定位环带

**条件定理，研究推导待复核。** 沿用[隐变量格壳](shell.md)的 W、H 及 $Y=\Phi+W_0$，$D$ 为有界开集。取 $|e|=1$，看 $K_e$ 的特殊共形流。以 $S$ 为报告得分，令
$$
                   T(x)=\left.\partial_s
                             E_s[\Phi_s(x)\mid Y]\right|_{s=0}.
$$
磁根和全部信号同步作变形。$x$ 不必在 $D$ 内。在域内，$T(x)$ 也是白报告得分对第 $x$ 个数据方向的一阶导数核，见[指定根的导数](point.md)。设 $E\supset D$ 为直径至多 $R$ 的球，$R\ge1$。对任意固定 $2\le p<\infty$，
$$
  \boxed{\quad
       \|T\|_{C^{1,\,3/2-q}(E;L^p)}\le C_p R^{7/2}.
  \quad}                                                            \tag{1}
$$
即先对实际数据取 $p$ 阶范数，再取位置和位置差的上确界。端点 $3/2-q$ 在这个顺序上成立。以下还给出精确的环带公式，**每项只需将一枚内根的预测变化与一份壳外速度的实际得分配对**，壳两边都可有观测。

## 外速度的条件配对

对 $r$ 取正二幂，含小于一的二幂，$\omega_r(x,z)=\omega((z-x)/r)$ 是固定光滑径向分解，支在 $1\le|z-x|/r\le4$，对 $z\ne x$ 有 $\sum_r\omega_r=1$。记
$$
 \begin{aligned}
      v_{x,r}(z)&=\omega_r(x,z)K_e(z-x),\\
      c_{x,r}(z)&=\omega_r(x,z)2\Delta\,e\cdot(z-x) .
 \end{aligned}                                                      \tag{2}
$$
不对分区函数补场权。对每个 $r$ 再取 $x$ 变量上的光滑单位分解 $\zeta_a(x)$，有界重叠、支在各自中心 $a$ 的半径 $r/100$ 小球，$\|\nabla^j\zeta_a\|_\infty\le C_j r^{-j}$。取以 $a$ 为心、半边长 $r/8$ 的壳，选[壳上的变量](shell.md#壳的选取) $Z$。它可以随 $a,r$ 改变，无需各份 $Z$ 同时实现。令
$$
 \begin{aligned}
    m^Z(x)&=E[\Phi(x)\mid Y,Z],\qquad m(x)=E[\Phi(x)\mid Y],\\
    S_{a,r,x}^Z&=S^Z[v_{x,r},c_{x,r}],\\
    T_r(x)&=\sum_a\zeta_a(x)\,
         E\big[(m^Z(x)-m(x))S_{a,r,x}^Z\mid Y\big] .
 \end{aligned}                                                      \tag{3}
$$
最后的预测都回到相同的实际报告。$S^Z$ 是[保留壳的插入 (3)](shell.md#保留隐变量的速度)。取 $l=10^{-3}\min(r,1)$，壳离内根和外速度分别至少 $20l$。则
$$
 \boxed{\quad
      T(x)=\sum_r T_r(x),\qquad
      \|T_r(x)\|_p\le C_p
            \begin{cases}
                 r^{5/2-q},&r\le1,\\
                 r^{7/2},&r>1 .
            \end{cases}
 \quad}                                                             \tag{4}
$$
$r>R$ 时这一项在 $E$ 内为零。右端估计先由[壳内预测 (1)](shell.md#预测的空间模量)的 $C_p l^{-\Delta}$ 和壳外速度 (3) 的
$$
                    C_p r^{3/2}l^{-\Delta}(r^2/l+r)
$$
相乘，条件 Jensen 及 Hölder 即得。此处 $S^Z$ 是对整张表求得的变量，未将外速度以外的实际观察删掉。

## 证明等式

取有界光滑磁报告圆柱 $F=F(Y)$，各阶导数有界，测试光滑紧支。先将 $K_e$ 换成 $K_e(\cdot-x)$，场权相应替换，记总生成元为 $\mathcal K_x$。两者之差为相似运动，故包括磁根在内的同步导数不变。设 $\Phi_\epsilon$ 是在 $x$ 附近取一枚半径 $\epsilon$ 光滑概率窗的磁读数。根据[实际导数的分子](point.md#在小概率事件上比较两个参数)，有
$$
 E[F T(x)]
     =\lim_{\epsilon\downarrow0}
        E\big[F(\mathcal K_x\Phi)_\epsilon+
            \Phi_\epsilon\langle DF,\mathcal K_x\Phi\rangle\big]
                           -E[F m(x) S].                            \tag{5}
$$
确实在每个固定盒上根的加权报告密度可用一根混沌展开。互离点的一阶形变导数核连续，按[固定根的严格阶乘 (1)](../concentration/anchor.md#结论)其二阶积分对根位置一致可积，故缩点也给一阶导数的收敛。报告对数导数的乘积项用相同的负矩即可。首项的磁读数二阶范数至多 $C\epsilon^{1-\Delta}$，由速度在 $x$ 二阶消失及换元可知。

在第二项插入 (2)。第 $r$ 档在 $\langle DF,\mathcal K_x\Phi\rangle$ 中是有限个有界系数乘磁窗，每窗的真场二阶范数至多 $C_F r^{4-\Delta}$，$r\le1$。这是把速度作用移到原测试与分区上，窗权至多 $C_F r$，支撑体积为 $O(r^3)$。因此所有 $r<100\epsilon$ 的总贡献绝对值至多 $C_F\epsilon^{4-q}$。对 $r\ge100\epsilon$，用[壳内根与壳外速度 (4)](shell.md#壳内根与壳外速度)得
$$
 E[\Phi_\epsilon\langle DF,
       (v_{x,r}\cdot\nabla+c_{x,r})\Phi\rangle]
     =\sum_a \zeta_a(x)
              E[F\,m_\epsilon^Z S_{a,r,x}^Z].
$$
$m_\epsilon^Z$ 表相同概率窗下的根预测。因窗离壳有正余量，右端仍有 (4) 中相应的可和上盖。于是可逐档取极限。

同样有
$$
          S=\sum_r\sum_a\zeta_a(x)E[S_{a,r,x}^Z\mid Y]
$$
于每个有限阶范数。先由壳外速度估计得绝对收敛，再配 $F$，由 (3) 所用的定义式及圆柱测试的逐档估计，右端配对为 $E\langle DF,\mathcal K_x\Phi\rangle$。这正是实际得分与 $F$ 的配对，稠密性给等式。代回 (5) 即得 (4)。

## 求位置导数

取 $1/2<\beta<1/2+D_2-q$。第 $r$ 档在 $x$ 处的 $l$ 单位 $C^{1,\beta}(L^p)$ 范数仍有 (4) 的上盖。说明如下。在 $x+B_l$ 内只需固定个 $a$，可以用稍大的支撑选择同一枚 $Z$。速度 (2) 对参数 $x$ 的任意 $j\le2$ 阶导数仍有同一个速度估计再乘 $C_j r^{-j}$，因为均是固定光滑模板的伸缩。$S^Z$ 对速度线性，由[实际速度上界](shell.md#保留隐变量的速度)按差商直接取得同样的强导数。乘分区权也只损失这类因子。$m^Z-m$ 的 $l$ 单位范数由[扣除共同噪声 (2)](shell.md#预测的空间模量)取得，条件投影到 $Y$ 时投影本身不动。用乘积法则即得所述上盖。

令 $d=|x-y|\le1$，$\gamma=3/2-q\in(0,1/2)$。对 $r\le1$ 有
$$
     \|\nabla T_r\|_p\le C_p r^\gamma,\qquad
     \|\nabla T_r(x)-\nabla T_r(y)\|_p
                      \le C_p r^\gamma\min(1,(d/r)^\beta).
$$
按 $r\le d$ 和 $d<r\le1$ 分别求和，得 $C_p d^\gamma$。大尺度的和至多 $C_p R^{7/2}d^\beta$，故得 (1)。

## 一份小尺度的统一误差

对 $0<h\le1$，将全表得分梯度在任意宽 $h$ 的格子中换成其关于位置的一次 Taylor 多项式，有
$$
  \left\|\left(\int_D |T-T_{\rm lin}|^2dx\right)^{1/2}\right\|_p
             \le C_p |D|^{1/2}
                   \left(h^{5/2-q}+R^{7/2}h^{1+\beta}\right).       \tag{6}
$$
中心取该格在 $E$ 中的一点即可。由上面的两段梯度模量，沿线积分再用 Minkowski 得到。多项式的系数仍由完整数据确定。(4) 在小半径端直接可和，但对于 $r\gg1$ 还没有给出 $m^Z-m$ 与外速度得分的条件协方差衰减。
