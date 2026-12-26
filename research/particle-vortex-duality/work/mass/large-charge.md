# 大整数荷的简单质量壳与绝对余隙

**条件推导，待复核。** 在同一 GG 物理处方，取真实单位流 $j$ 和非零整数单极荷 $b$，$c_e=e/(2\pi)$。假定[弹性核](../radial/compton.md#输入和结论)的前两项，最低壳 $m=m_b>0$ 为单极检出的简单标量，整扇区其余不变质量至少 $m+\ell$，真空单流质量至少 $\ell$。$\ell>0$ 不要求与 $m$ 一致成比例。若[谱加法](addition.md#结论)适用，整扇区有余隙 $\ell$ 已排除比 $\ell$ 更小的中性正质量；非真空光锥谱也可用相对动量排除。这里仍明确保留单流条件。

## 结论

取 $\gamma=\min(1/4,\ell/m)$，则有数值常数 $C$ 给
$$
           \boxed{\qquad
                   \frac{|b|\sqrt m}{c_e}\le
                          C\gamma^{-1}\log(2/\gamma).
                   \qquad}                                        \tag{1}
$$
此处不要求额外的[静态压强](static-charge.md)，使用原 Maxwell 带界。未把单极本身在高能的常数假设为对 $b$ 一致，也不要求单极留数有一致正下界。初始半径可用[单外腿延拓](../radial/channel.md#固定平面给全部充分大的质量)的候选论证，也可用[直接交换子证明](analytic-charge.md#何时有整块实动量片的光滑核)的局部制备条件，后一途径不需穿越的输入。

固定物理处方，沿满足上述假设的 $|b|\to\infty$，若 $m_b$ 有共同正下界，则
$$
                  \ell_b\le
                   C\,\frac{c_e\sqrt{m_b}}{|b|}
                         \log(2+|b|\sqrt{m_b}/c_e)
                         = O\big(|b|^{-1/2}\log(2+|b|)\big).
                                                                    \tag{2}
$$
确实 $x=|b|\sqrt m/c_e$ 充分大时 (1) 给 $\gamma\le C'\log(2+x)/x$，此时 $\gamma=\ell/m$。再用 $m_b\le|b|m_1$。固定处方若至少一枚这样的壳有正单流隙，则[有限删除上界](flux.md#结论)已给全荷正下界，故 (2) 也用于其余简单壳的带荷余隙本身。特别，固定有隙处方不能有任意大整数荷的简单最低壳都保持同一个正的**绝对**隔离距离。

## 质量换算及小复盘

以下在质量单位工作。把 $1/m$ 长度的实时间流再乘 $\sqrt m/c_e$，记为 $j'$。按[点流界 (3)](flux.md#两种单场的能量界)与[空间窗的点时间型](../lattice/real.md#从空板撤去到有限能带)，能量带投影 $P_L$ 上有
$$
 \begin{aligned}
     \|P_L j'^0(0,0)P_L\|&\le C(1+L)^{3/2},\\
     \|P_L j'^0(0,f)P_L\|&\le C(1+L)^{1/2}\|f\|_2 .
 \end{aligned}                                                     \tag{3}
$$
具体，物理时间板对单位磁通一次插入的代价至多 $C c_e$ 乘测试二范数。换到质量单位，此代价乘 $m^{-1/2}$，被附加因子消去。按通常反演撤去宽 $(1+L)^{-1}$ 的小固定倍时间平均即可。这给出 (3) 的共同常数。

写 $f_b(s)$ 为 $j'$ 在该标量壳上的弹性函数，$s=(p-q)^2$，$p^0=E_\mathbf p=\sqrt{1+|\mathbf p|^2}$。由[弹性核 (2)–(3)](../radial/compton.md#输入和结论)，
$$
                f_b(0)=b\sqrt m/c_e,\qquad
      F(z)=f_b\big(2(1-\sqrt{1+z^2})\big).
$$
$F$ 至少在 $|z|<c\gamma$ 解析。核对所需的半径：取[固定平面 (2)](../radial/channel.md#两条腿和一个复变量)中 $M=N=1,d=\gamma,L=1+\gamma$，$u^0=\gamma/16$。截去外壳后，数据支撑总有 $|\kappa|\ge15\gamma/16$，因为第二种支撑有 $|\kappa|\ge1+\gamma-\sqrt{v^2}\ge\gamma$。在 $k=(1-\sqrt{1+z^2},-z,0)$ 时，分母 $(k-u)^2-\kappa^2$ 在零点的模至少 $c_0(\gamma^2+|\mathbf u|^2)$，变化至多 $C(|z|^2+|\mathbf u||z|)$，故在所述小盘无零。[整函数差](../radial/retarded.md#延迟支撑与整函数)不缩半径。这一步只要求每份理论内存在解析芽，尚无共同的模上界。

## 给交换子估计保留隙的幂

取[压缩交换子的低频矩 (4)](../radial/compton.md#低频矩在空间动量上一致解析)，以 $j'$ 代替 $j$，两端壳动量片取 $|\mathbf p|\le c_1\gamma$。有
$$
       \|C_j(\mathbf k)\|\le C\gamma^{j-2}
                 \qquad(j=0,1,\quad|\mathbf k|<c_2\gamma)
                                                                    \tag{4}
$$
在复球内成立。为见常数一致，先在实球对 $\mathbf k$ 求 $n$ 阶偏导。由于频率切口 $\chi$ 只在 $\gamma/8$ 与 $\gamma/2$ 间变动，两排序的能差落在平顶或支撑外，按该页用随 $n$ 选的卷积切口。把 $\omega$ 换成 $\gamma\omega'$，$\chi(\omega)\omega^j$ 的时间逆变换及其固定阶时间导数有共同界
$$
       C^{n+1}(n+1)^{n+C_0}\gamma^{1+j}
                                     (1+\gamma |t|)^{-n-4}.
$$
插入位置支撑 $|\mathbf x|\le |t|+3$ 的同一平滑截断。算子值分布只需要固定阶时间导数的时空 $L^1$ 半范数，因 (3) 逐能带相乘后按时间分部积分即可。故代价再乘 $(|t|+3)^{n+2}$ 积分，给
$C^{n+1}n!\gamma^{j-n-2}$。这就给出 (4)。

令 $D(\mathbf k)=C_1(\mathbf k)-C_0(\mathbf k)(E_{\mathbf P}-E_{\mathbf P-\mathbf k})$，按[消去一个排序 (6)](../radial/compton.md#消去一个排序)。在所用壳片上能差为 $O(\gamma^2)$，故 $\|D(\mathbf k)\|\le C\gamma^{-1}$。将 $\mathbf k$ 取 $(z,0)$，设 $r_*=c_3\gamma$，$c_3$ 为足够小固定数，
$$
             A(r)=\max(1,\sup_{|z|\le r}|F(z)|),
                  \qquad r_*\le r\le2r_* .
$$
若 $r+h\le 2r_*$，取 $|z|=r$ 实现模最大值，先设 $A(r)>1$。按该核公式，中心 $\mathbf p=\mathbf q=0$ 的核模至少 $c\gamma^2 A(r)^2$。两端复动量在 $c_4 h$ 小球内时，能差因子至多 $C\gamma^2$，另外两个函数的自变量 $s$ 都满足
$$
                 -s+s^2/4=z^2+O(c_4\gamma h).
$$
因 $r\ge c_3\gamma$，选 $c_4$ 足够小，使开方的模长不大于 $r+h$。故该核上界 $C\gamma^2 A(r+h)^2$。此处用 $F$ 为偶及算子矩阵元的解析唯一性。Cauchy 对动量导数多付 $C/h$。

如[空间平均的递推](../radial/compton.md#空间平均和解析上界的递推)，两端用半径 $l=c h A(r)^2/A(r+h)^2$ 的单位质量正窗，平均后仍保留至少一半的中心模。两窗二范数各至多 $C/l$，故
$$
   \gamma^2 A(r)^2\le C\gamma^{-1} l^{-2},
       \qquad A(r)\le C\gamma^{-1/2}h^{-1/3} A(r+h)^{2/3}.
$$
后式在 $A(r)=1$ 时也成立。取 $r_j=(2-2^{-j})r_*$，$h_j=r_{j+1}-r_j$，迭代对数。$\gamma$ 的总损失为 $(1/2+1/3)\sum_{j\ge0}(2/3)^j=5/2$，尾项逐理论消失。因此
$$
                    \sup_{|s|\le c_5\gamma^2}
                               |f_b(s)|\le C\gamma^{-5/2}.         \tag{5}
$$
这里再用 $F$ 偶及 $z^2=-s+s^2/4$。

## 在实转移方向用一次空间测试

(5) 只给一个粗的复邻域上盖。要改进幂，用 (3) 第二行。取实非负二范数一的波包 $\psi_\gamma(p)=\gamma^{-1}\psi(p/\gamma)$，$\psi$ 光滑紧支于动量原点附近，在更小球为正。以下平面变量用 $d^2p$。记
$$
 \begin{split}
      H(k)&=\int W(p,k)
               f_b\big((E_{p+k}-E_p)^2-|k|^2\big)\,d^2p ,\\
      W(p,k)&=\psi_\gamma(p)\psi_\gamma(p+k)
            \frac{E_p+E_{p+k}}{2(2\pi)^2\sqrt{E_pE_{p+k}}}.
 \end{split}
$$
即同一波包配对中的转移密度，插入 $j'^0(0,f)$ 后是 $H$ 配 $\widehat f$，空间 Fourier 的方向符号不影响估计。按 (3) 和 Plancherel，$\|H\|_2\le C$。波包取得充分小，两动量的能差为 $O(\gamma^2)$。由 (5) 的导数界 $C\gamma^{-9/2}$，
$$
                  H(k)=f_b(-|k|^2)\int W(p,k)\,d^2p
                                            +O(\gamma^{-1/2})
                        \qquad(|k|\le c_6\gamma).
$$
该圆盘内积分有共同正下界，误差的二范数为 $O(\sqrt\gamma)$。改写径向积分得
$$
                \int_0^{c_6^2\gamma^2}|f_b(-s)|^2\,ds\le C .       \tag{6}
$$

取 $0<c_7<\min(c_5/2,c_6^2)$，$G(t)=f_b(-c_7\gamma^2 t)$。由 (5)–(6)，$G$ 在 $|t|\le2$ 内模至多 $C\gamma^{-5/2}$，在 $[0,1]$ 的二范数至多 $C\gamma^{-1}$。取次数 $n=\lceil4\log_2(2/\gamma)\rceil$ 的 Taylor 多项式 $P$，在该实段误差至多 $C\gamma^{-5/2}2^{-n}$。而
$$
                       |P(0)|\le (n+1)\|P\|_{L^2[0,1]} .
$$
确实平移的正交归一 Legendre 多项式在端点模为 $\sqrt{2j+1}$，平方求和开根恰为 $n+1$。由 $P(0)=b\sqrt m/c_e$ 即得 (1)。

若另有[统一静态真空压强](static-charge.md#一份无点源读数)，可对未额外缩小的单位流用前述复盘证明至 (5)，得到 $|b|\le C\gamma^{-5/2}$，常数依赖该项压强界。即使 $m$ 很小，这也使满足同一相对隔离条件的荷数只能取有限个值。这里没有从静态压强取得空间二范数的 (3) 第二行，故未在这个版本照搬 (6)。

## 恒源半宽和必须出现的内部低能

仍固定一个物理处方。设 $m_J>0$，取 $a=m_J/2$，故 $m_b\ge a$ 对所有 $b\ne0$。记
$$
      \tau_b=\inf_{u\ne0,b}(m_u+m_{b-u}),\qquad
      \mathcal B_\eta=\{\,b\ge1:\tau_b-m_b\ge\eta\,\},
                              \quad 0<\eta<a .
$$
这里允许正负荷拆分，$\tau_b$ 只读两份非零荷。由[真实恒源半宽](../current/width.md#结论)有
$$
 \boxed{\qquad
    (1-\eta/a)\inf_{b\in\mathcal B_\eta}\frac{m_b}b
                   \le h_*\le\inf_{b\in\mathcal B_\eta}\frac{m_b}b .
         \qquad}                                                   \tag{7}
$$
特别 $\mathcal B_\eta$ 非空。如[大荷的二簇拆分](tube.md#至少一枚高荷低于所有二簇阈值)，从任意 $b\ge1$ 开始，把 $|j|\notin\mathcal B_\eta$ 的非零荷 $j$ 拆成两份非零荷，使总质量增加小于 $\eta$。下确界无需取到。已有 $n$ 份时，
$$
                   na\le\sum m_j\le m_b+(n-1)\eta .
$$
故终止且总质量至多 $m_b/(1-\eta/a)$，终止份额的绝对荷之和至少 $b$。取总质量与绝对荷的比即得左界，右界直接由半宽公式。

若 $h_*=0$，则对每个 $0<\eta<a$ 都有 $b\to\infty$ 的一列满足
$$
                         \tau_b-m_b\ge\eta,\qquad m_b/b\to0 .
$$
若它们仍有被单极检出的简单最低标量壳及上述局域性与解析输入，(2) 表明每一份孤立底壳的下一不变质量距它至多 $o(b^{-1/2}\log b)$。这是**严格在二簇阈值以下**的内部谱。若不孤立或出现简并，须另外保留这些可能性。

反过来，若只在 $\mathcal B_\eta$ 的所有充分大整数上假定本页的简单壳输入，并有共同严格正的绝对余隙，则 $\mathcal B_\eta$ 必有限，且
$$
                         h_*\ge(a-\eta)/\max\mathcal B_\eta>0 .
$$
没有把二簇阈值与实际第二质量预先等同，也没有证明这种共同余隙。该判据只用一个固定的 $\eta$。
