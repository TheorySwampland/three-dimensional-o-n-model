# 磁向的二次力与剩余的输出因子

**原格研究推导，待复核。** C196 在 [C195](constant.md#结论) 的低速窗口，$t=t_i$ 为报告时刻，$\ell=\log b$，$a=|e|$，$w=o(a^2)$。$Z=Z_t^0$，$\Lambda=A_{\rm m}^{-1}D\Phi(x)$ 如 [C192](match.md#结论)，$x=x^\sharp(t)$，$h=h(Z)$，$\mathcal T=4\pi\mathcal T_0(Z)$。$D=D_*(t)$，$D_{\rm m}=P_{\rm m}D|_{S_{\rm m}}$。记 $R_\ell(z)=\int_0^\ell e^{-sz}\,ds$。$\widetilde F$ 为 [C189](metric.md#结论) 的检测柱一步漂移延拓。

## 结论

有实际磁向读数 $Y_{\rm m}=Y_{\rm m}(t)$，沿轴局部绝对连续，在所用段上有
$$
 \begin{gathered}
       |Y_{\rm m}(t_i)|\le C a^2,\qquad
          |Y_{\rm m}'|\le C a^{1-\epsilon} w+\mathrm{tail},\\
 \boxed{\quad
     R_\ell(D_{\rm m})^{-1}\Lambda\,\widetilde F(x)
        =V_{\rm m}-\tfrac12 P_{\rm m}\mathcal T(h,h)
             + D_{\rm m}Y_{\rm m} + O(a^{2+\delta})+\mathrm{tail}
                 \quad}                                             \tag{1}
 \end{gathered}
$$
某 $\delta>0$。$\epsilon>0$ 是 C195 的预定小损失，可固定小于 $1/4$。这里 (1) 在报告时刻读取，保留 $D_{\rm m}$ 对整个输出的作用。与 [C131 (1)](beta.md#结论) 的 $o(a^2)$ 相比，未知的低速比只出现在显式的 $V_{\rm m}$ 和尾中。未用 $D_{\rm m}$ 的非零本征值的下盖。

## 滤波时保持全部三次递推

令 $z_n=z(R b^n)$ 如 C195，$z_0=e+m$。用同一个起层，按 [C129 (3)](weight.md#局部壳的有限带)、[C195 (2)](constant.md#三次活动始终以同一份输入读取) 在固定样本上得
$$
       z_{n+1}=e^{-\ell D}z_n+\mathcal N(e,e)+O_\star ,
\quad
       \mathcal N(e,e)=-\tfrac12 b^3\lambda_{3,bR}
           \int (\theta(y/b)-\theta(y))\,
                 W_3(t)e\,\tau^*_{e^t y} W_3(t)e\,d^3y .
                                                                    \tag{2}
$$
$O_\star=O(a^{2+\delta})$，后文可减小 $\delta$。冻结传递时只付 $O(w a)$，冻结壳行时用[固定壳读数](speed.md#保留实际壳并只在有限样本上取导数)。同 [C135](speed.md#保留实际壳并只在有限样本上取导数) 的换元，保留**全部**输出，并用 $D e=O(a^2)$，有
$$
       \mathcal N(e,e)=R_\ell(D)\mathcal B_t(e,e)+O_\star .
$$
$\mathcal B_t$ 为该页末节的实际壳。由 [C184 的实际远壁读数](energy.md#壳上读数的输出端)，
$$
          \mathcal B_t(e,e)
             =-\tfrac12\mathcal T(e,e)+D K_t(e,e)+O(a^3).
                                                                    \tag{3}
$$
若要对 (2) 的原始壳直接用远壁公式，先令 $\theta$ 的支撑足够小。上述换元只须对导数所在的固定壳使用该公式。

对 [Ca6 (2)](../calibration/chart.md#对任意主尺度的匹配) 的共同采样多项式 $\Pi(E)$，同时消去 C195 的全部非目标频率，并令 $\Pi$ 对
$$
                      (u-1)\det(u1-e^{-\ell D})
$$
取余一。按[合流采样的选择](../calibration/actual.md#相邻层的两个频率集合) 仍有固定次数及共同系数上盖。故 (2) 中的整个齐次及非齐次三次递推在 $n$ 处都保留到 $O_\star$。$\Pi$ 亦保留常数。现在只取 $n=0,1$，由实际点矩的匹配得
$$
 \begin{aligned}
         0&=A_{\rm m}m+A_{\rm x} e+C(Z,h)(e,e)+O_\star ,\\
   \Phi(x^\sharp_{i+1})-\Phi(x)-D\Phi(x)\widetilde F(x)
           &=A(Z)(z_1-z_0)+O_\star .
 \end{aligned}                                                       \tag{4}
$$
确实在零步 Ca6 左侧是 $O(d^{\rho+1})$。一步时，形式点矩先用 [Ca7 (1)](../calibration/common.md#固定坐标) 的 Whitney 精度读作 $\Phi(x+\widetilde F(x))$，允许代入 $\mathcal F_z$ 的高阶截断，$\widetilde F=O(a^2)$ 由 [C140](static.md#完整矩阵作用在真实列上) 和 $\widetilde F=f+o(|f|)$。故二阶 Taylor 费用是 $O(a^4)$。此处始终保留 $\widetilde F$ 的实际值，没有把 $o(|f|)$ 用作正幂。

## 零步的作用

定义
$$
      \mu(t)= -A_{\rm m}(Z)^{-1}
                           \big(A_{\rm x}(Z) h+C(Z,h)(h,h)\big).
$$
因 $\|A_{\rm x}\|=O(a)$，$h-e=O(a^{2-\epsilon})$ 及 C195 的 (1) 给 $\mu(t_i)=m+O_\star$。所以报告时刻 $\mu(t_i)=O(a^2)$。由同一式及 C192，$\mu$ 的导数至多 $C a^{1-\epsilon} w+\mathrm{tail}$。这一步可只用 $h-e$ 的严格超一次，若用该精度便把本页和 C195 的 $\epsilon$ 都取小于所得的正幂。$\mu$ 不含整数采样次数或跨两次访问重新选取的权。

## 保留真实一步的积分矩阵

由[实际表的折回微分](../extended/flow.md#结论)及 [C191 (1)](fold.md#结论)，
$$
     \Phi(x^\sharp_{i+1})-\Phi(x)
        =A_{\rm m}(Z) R_\ell(D_{\rm m}) V_{\rm m}
                            +O(a w+w^2)+\mathrm{tail}.
$$
这里先冻结 $D$ 和 $A$，由 $V'=-DV+O(w^2)$ 及 $D',A'=O(w)$，费用 $O(w^2)$。交叉块 $O(a)$。另一方面 $z_1-z_0=O(a^2)$，故 (4) 中的 $A_{\rm x}$ 只付 $O(a^3)$。由 (2)–(3) 及 $e^{-\ell D}-1=-R_\ell(D)D$，
$$
 \begin{aligned}
    P_{\rm m}(z_1-z_0)
       &=R_\ell(D_{\rm m})
           \left(-P_{\rm m}D e-D_{\rm m}m
                  -\tfrac12 P_{\rm m}\mathcal T(e,e)
                        +D_{\rm m}P_{\rm m}K_t(e,e)\right)+O_\star\\
       &=R_\ell(D_{\rm m})
           \left(\tfrac12 P_{\rm m}\mathcal T(e,e)
             -D_{\rm m}\big(m+Q_t(e,e)-P_{\rm m}K_t(e,e)\big)\right)
                                                     +O_\star .
 \end{aligned}
$$
第一行换成磁压缩时每个被漏掉的块均已乘 $O(a^2)$。第二行用 [C193 (1)](coupling.md#结论)。由于 $R_\ell(0)=\ell$，其逆共同有界。代回 (4)，以
$$
               Y_{\rm m}=\mu(t)+Q_t(h,h)-P_{\rm m}K_t(h,h)
$$
即得 (1) 及两处上盖。
