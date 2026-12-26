# 正质量区间无对数的平方根连续模

**条件定理，研究推导待复核。** 在[正隙无零盘](disk.md)的温区内，设 $m_R(t)=R m_{\rm ax}(\beta_c-t/T_R)$。在一致有 $0<a\le m_R\le A$ 的紧区间 $J$ 上，
$$
                \boxed{\qquad
          0\le m_R(t+u)-m_R(t)\le C_J\sqrt u ,
                     \quad 0<u\le1,\quad t,t+u\in J .
                 \qquad}                                           \tag{1}
$$
没有磁场尺度条件。同样适用于[共同子列质量函数](rate.md#同一升温列的真实质量)正区间内的紧集。本页消去[二次代价证明](winding.md)的对数，未得到有限导数。

## 扭角系数除去同温配分

在边长 $nR$ 的立方环面，$n$ 取充分大的二幂，令
$$
         H_n(z)=
             \frac{1}{2\pi}\int_0^{2\pi} e^{-\mathrm i\alpha}
             \frac{Z_{nR}(b_R(t+z),\alpha)}
                  {Z_{nR}(b_R(t+z),0)}\,d\alpha .
$$
[无零盘 (1)](disk.md#结论)取 $L=3n$，所有参数同为 $z$。扭角上界及[真空下界 (3)](disk.md#归纳目标)使用了完全相同的三阶减除。于是存在 $d>0$，$H_n$ 在 $r=d/\sqrt n$ 的盘内全纯且满足
$$
  \begin{aligned}
       n^{-1}\log |H_n(z)|&\le C_J &&(|z|\le r),\\
       \left|n^{-1}\log H_n(x)+m_R(t+x)\right|
                         &\le C_J\log n/n &&(x\in[-r,r]).
  \end{aligned}                                                       \tag{2}
$$
第二式因实轴恰为[绕数一的概率 (2)](winding.md#绕数等于一的概率)。可用[全温带连续模](modulus.md)预先将 $J$ 稍微扩大，仍有一致正隙。

## 平方根的临界积分

保留[两段调和测度](modulus.md#两条割段的调和测度)及[负段精确系数](winding.md#负割段的处理)的记号。固定 $\Lambda\ge4$，$n\asymp(\log(e/u)/u)^{2/3}$，故小 $u$ 时 $\Lambda u<r/10$。对 (2) 应用相同的次调和比较，$\Delta=m_R(t+u)-m_R(t)$，得到
$$
  \begin{aligned}
      (1-\omega(S))\Delta
        &\le C_J u^{2/3}\log^{1/3}(e/u)
           +\int_{\{v(y)\le r\}} [m_R(t+u)-m_R(t-v(y))]\,d\nu(y),\\
            v(y)&=u\frac{\Lambda+y^2}{1-y^2},\qquad
      d\nu(y)=\frac{\sqrt\Lambda\,dy}{\pi(\Lambda+y^2)}
                                      \quad(-1<y<1).
  \end{aligned}                                                       \tag{3}
$$
这里只付 $\log n/n$ 和外圆质量 $\omega(S)\le C_\Lambda u/r$ 两项。特别没有把 $H_n$ 的分母当成常数。用到
$$
              \int_{-1}^1\sqrt{\frac{u+v(y)}u}\,d\nu(y)=1 .
$$

取 $\eta=1/24$，在小 $u$ 置 $g(u)=\sqrt u(1-u^\eta)$，之后延拓为正常数。由于 $u+v\ge(1+\Lambda)u$，在 $v\le r$ 有
$$
        g(u+v)/g(u)\le \sqrt{(u+v)/u}\,(1-c_\Lambda u^\eta).
$$
在扩大的温带 $[t_*,T]$ 上对 $h>0$ 置
$$
            B_R(h)=\sup_{\substack{t_*\le x<y\le T\\y-x\ge h}}
                        \frac{(x-t_*)^3[m_R(y)-m_R(x)]}{g(y-x)} .
$$
取 $u\ge h$。若 $s=t-t_*\le r u^{-2\eta}$，则 $s^3/g(u)\lesssim u^{1/2-6\eta}$，只用质量上界即可。否则 $s^3/(s-v)^3\le1+C u^{2\eta}$。结合 (3)，因 $\omega(S)=o(u^\eta)$，在足够小的 $u$ 上有
$$
         \frac{s^3\Delta}{g(u)}
                  \le C u^{1/6}\log^{1/3}(e/u)
                             +(1-c u^\eta)B_R(h).
$$
第一项为 $O(u^\eta)$。取最大值，较大 $u$ 用质量上界，即知 $B_R(h)\le C_J$ 与 $h$ 无关。令 $h\downarrow0$，在原 $J$ 上 $s$ 一致离零，得到 (1)。
