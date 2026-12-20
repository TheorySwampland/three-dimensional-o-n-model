# 相邻电荷曲率之间的下界

沿用[有限截面的严格电荷凸性](charge-face.md)的 $T,\lambda_j,E_j,\psi_j$，固定 $N\ge3$。本页给一个不需两旁扇区内部谱隙的定量估计。记
$$
  d_j=E_j-E_{j-1},\qquad
  \gamma_j=d_{j+1}-d_j,\qquad
  P_j=T|_j/\lambda_j,\quad \Pi_j=|\psi_j\rangle\langle\psi_j|,\qquad
  e^{-\Delta_j}=\|P_j-\Pi_j\|.
$$
对任意 $q\ge1$ 和一个截面位置 $v$，置
$$
       d=d_{q+1},\qquad \Delta=\Delta_q,\qquad
       u=\frac{|\langle\psi_{q+1},z_v\psi_q\rangle|^2}{2(q+1)} .
$$
三者均严格正，且 $u\le1$。

**定理。** 设整数 $l\ge n\ge1,\ g\ge1$ 满足
$$
    n\gamma_{q+1}\ge\log(2/u),\qquad
       l d\ge\log(2/u),\qquad l\Delta\ge2\log(8/u)+2nd .
$$
则有绝对常数 $c>0$，使
$$
 \boxed{\quad
    (2n+l+2g)\gamma_q+e^{-g\Delta}
                    \ \ge\ c\, u^{10} e^{-(6n+4l)d}.
 \quad}                                                               \tag{1}
$$
例如给定 $c_0>0$，若 $d\le1$，$\gamma_{q+1}\ge c_0d$ 且 $\Delta_q\ge c_0 d$，则
$$
                  \gamma_q\ge c_1 d\, u^{C_1}                         \tag{2}
$$
其中 $c_1,C_1>0$ 只依赖 $c_0$。依次向上取整，可使 $n,l$ 都在 $C(c_0)d^{-1}\log(8/u)$ 以内。选 $g$ 也在一个这样的上界内，使指数余项至多为右侧一半，即得 (2)。这里不预设 $u$ 对截面大小有正下界，故 (2) 仍可退化。与[圆周模型的近线性振幅检验](../large-charge/multiplet.md)相比，这里使用第三轴的奇扇区来测量下一档曲率。

## 有间隔的有限字

只在 $v$ 点沿时间取四个位置 $0,n,n+l,2n+l$，记四个 $U$ 自旋为 $U_i$。对 $|t_i|<1$，写 $W=\prod_{i=1}^4(1+t_i U_i)$，允许部分 $t_i$ 为零。用 $P_j$ 在相应时间之间传递，两端各多留 $g$ 步，得算子 $D_j$，总长 $m=2n+l+2g$。记 $m_j(W)=\langle\psi_j,D_j\psi_j\rangle$，把三个扇区 $q-1,q,q+1$ 简记为 $-,0,+$。令 $\eta=m\gamma_q+e^{-g\Delta}$。则
$$
                m_0(W)^2\ge m_-(W)m_+(W)-C\eta.                      \tag{3}
$$

确实，把同一段和它的时间倒序交替重复 $k$ 次。[余轴仿射因子的系数比较 (2)](charge-face.md#余轴的仿射因子)应用于两端各加指定荷的自由柱，取 $2k$ 次方根再送 $k\to\infty$，给出
$$
           \|D_0\|^2\ge e^{-m\gamma_q}\|D_-\|\,\|D_+\|.
$$
这里真实转移的每段贡献 $\lambda_j^m$，端部阶乘在开根后消失。范数能够读出是因为 $D_j^*D_j$ 在角 Fourier 及平面外坐标表示中有严格正核，带荷自由端向量对其首态的投影严格正。另一方面 $\|D_j\|\ge m_j(W)>0$，$\|D_j\|\le16$。只在中间扇区，将左右两段 $P_q^g$ 先后替换为 $\Pi_q$，给 $\|D_0\|\le m_0(W)+32 e^{-g\Delta}$。合起来即得 (3)。

## 横向二点之差

写 $C_e(s)=m_e(U_{v,0}U_{v,s})$，$e=-,0,+$，以及 $d(s)=C_0(s)-C_+(s)$。记 $r=e^{-d}$。由[奇扇区首值及投影 (5)](charge-face.md#奇扇区的首值)，正谱给 $C_0(s)\ge u r^s$，$C_0(s)\le r^s$，$C_+(s)\le r^s e^{-s\gamma_{q+1}}$。故
$$
                 \tfrac12 u r^s\le d(s)\le r^s\qquad(s\ge n).          \tag{4}
$$
以下可设 $\eta<1/4$。对所用四个时刻间任一正距离 $s$，在 (3) 只开一对因子，令相应系数乘积为 $\pm\sqrt\eta$，得
$$
            |2C_0(s)-C_-(s)-C_+(s)|\le C\sqrt\eta .                  \tag{5}
$$
平方项只用二点的绝对值至多一。若余项为零可取极限。

写 $H_e=m_e(U_1 U_2 U_3 U_4)$。两对因子关于中面互为反射。用首投影分解中间的 $l$ 步得
$$
     H_\pm\ge C_\pm(n)^2,\qquad
     H_0\le C_0(n)^2+e^{-l\Delta}.
$$
因此令 $a=d(n)$，由 (4)、(5) 及 $l\Delta$ 的条件，
$$
        2H_0-H_--H_+\le-2a^2+C\sqrt\eta+2e^{-l\Delta}
                                   \le -a^2+C\sqrt\eta .              \tag{6}
$$
这一步仍只用了中间扇区的谱隙。

## 定量相消

取 $w=(1,-z,1,-z)$。选择 $z$ 满足
$$
    d(n+l)(1+z^2)-z\big(2d(n)+d(l)+d(2n+l)\big)=0,\qquad
                         u r^l/8\le z\le1 .                           \tag{7}
$$
确实，零处为正，一处非正，因为 $d(n+l)\le r^{n+l}\le u r^n/2\le a$。将根代回用 (4)，分母上界为 $4r^n$，得下界。

在 (3) 中用 $t_i=\sqrt h w_i$，$0<h\le1/16$。按反号对称，
$$
        m_e(W)=1+hV_e+h^2 z^2 H_e,\qquad
            V_e=\sum_{i<j} w_iw_j m_e(U_i U_j).
$$
(7) 给 $V_+=V_0$，(5) 给 $|V_--V_0|\le C\sqrt\eta$。由 $|V_e|\le6$、$|H_e|\le1$ 和 (6)，得
$$
 \begin{aligned}
    -C\eta
     &\le m_0(W)^2-m_-(W)m_+(W)\\
     &\le C h\sqrt\eta
       + h^2 z^2(1+hV_0)(-a^2+C\sqrt\eta)+2h^4 z^4 .
 \end{aligned}
$$
取 $h=a/16$，末项能吸收到负项的一半中。于是
$h^2 z^2 a^2\le C(\eta+h\sqrt\eta)$，从而 $\eta\ge c a^6 z^4$，由 (4)、(7) 即得 (1)。
