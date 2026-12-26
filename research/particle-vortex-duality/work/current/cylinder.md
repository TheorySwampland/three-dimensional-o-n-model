# 大荷下的一层径向净流偏置

**条件定理，研究推导待复核。** 采用[全格距整数荷与流](harmonic.md)的非零共形磁极限、临界标准柱界及单盒预测 (P)。$X$ 是实际净流的连续极限，含同键接触，单位是 $z=e^{\mathrm i\theta}$ 的荷。写 $x=e^t\omega$，用圆柱 $\mathbb R\times S^2$ 的度量 $dt^2+d\omega^2$ 及其体积元 $dV=dt\,d\omega$。真实一形式窗按坐标拉回，不乘其它幂。记 $\mathbb E_k$ 为[球面上正端点律](sphere.md#圆球上的实净流测度)在原点放 $k$、无穷远放 $-k$、除以该二点的净流律，$k$ 为正整数。$t$ 增加是净流从正荷到负荷的方向。每个 $k$ 先固定并取连续极限。

## 结论

令 $c_*>0$ 为[同列的平面化学势系数](stereo.md)，即 $G(s)=c_*|s|^3$，令
$$
             u_*=(12\pi c_*)^{-1/2},\qquad
             l_*=\frac{2}{3}u_*=\lim_{k\to\infty} L_k/k^{3/2}.
$$
任意实光滑紧支一形式 $F$ 在圆柱上有
$$
   \boxed{\quad
      \limsup_{k\to\infty} k^{-3/2}
            \log\mathbb E_k e^{\sqrt{k}\,X(F)}
        \le c_*\int_{\mathbb R\times S^2}
                   \big(|F+u_*dt|^3-u_*^3\big)\,dV .
        \quad}                                                      \tag{1}
$$
上界允许先取 $F+d\phi$ 再对所有圆柱上光滑紧支 $\phi$ 取下确界。两侧在 $F=0$ 处同值，右侧的一阶项为 $\int F_t\,dV/(4\pi)$。给定固定紧支撑和共同 $C^2$ 界，(1) 中上估误差可取一致的 $o(1)$。未断言任意固定非零 $F$ 的极限取等。

## 径向反射与迭代

先固定 $d>0$，$\operatorname{supp}F\subset(0,d)\times S^2$。定义一层 $T_F$ 的矩阵元。内词 $V$ 在单位球内，外词是 $W$ 的径向共轭反演再向外伸缩 $e^d$，每腿带其伸缩权。两者之间插入 $e^{sX(F)}$，其中 $s=\sqrt k$。记所得未归一读数为 $(W,T_F V)$。无窗时就是 $(W,e^{-dD}V)$。若在反演词中还带有流窗，作为真实流指数的反射规则是**负**几何反射。球壳在 $t\mapsto d-t$ 下的反射窗记为
$$
         F^\dagger(t,\omega)
                  =F_t(d-t,\omega)\,dt-F_{\rm tan}(d-t,\omega).
$$
因此 $\langle F,dt\rangle$ 的符号保留。按照[含接触共形变换](sphere.md#结论)，球反射正性由映成平面的正性得到。具体将测试的复角源取为 $-i s F$，共轭产生负号。若映射极点在同侧读数支撑上，可换球反射面上一枚极点，因所有读数与反射面留正间隔。

先只在有正间隔的形式词上写拼接，尚不需 $T_F$ 是有界算子。将整个内球及插入层缩回单位球就是 $T_F V$ 的形式向量。故其反射平方是 $(V,T_{F^\dagger}T_F V)$。对非零的普通磁词 $V$，连续用反射 Cauchy，$m=2^j$，有
$$
     \frac{|(V,T_F V)|}{\|V\|^2}
       \le \left(\frac{(V,(T_{F^\dagger}T_F)^{m/2}V)}
                               {\|V\|^2}\right)^{1/m},
                        \qquad j\ge1.                              \tag{2}
$$
确实第一步给 $m=2$，此后整段关于中面自伴，逐步平方即可。右侧即在 $0<t<md$ 把 $F,F^\dagger$ 交替平移，记合成窗为 $F^{(m)}$。这一步对**同一** $V$ 使用，避免在取多层时重复支付磁端点费用。

## 含端点的多层上界

取 $V$ 为单位球内避开原点、互离非负窗的 $k$ 枚同号正磁腿。给 $u>0$，令 $\chi_m$ 是 $(0,md)$ 内的光滑端切口，在仅有固定长度的首尾带外等于一，介于零和一。令
$$
                      B_m=F^{(m)}+u\chi_m\,dt .
$$
真带荷流在每个中间截面的总通量为 $k$，即 $X(\chi_m\,dt)=k\int\chi_m(t)dt$，由 Ward 取势的两端为常数即可。用[球壳弱磁场的正系数 (3)](rung.md#两端只付荷数的一次项)，取 $T=e^{md}$，则
$$
 \log (V,(T_{F^\dagger}T_F)^{m/2}V)
   \le C_V+(3-\Delta)kmd
             -ksu\int\chi_m+P_{h_T}(s B_m),
                  \qquad h_T=e^{-(3-\Delta)md}.                   \tag{3}
$$
这里 $B_m$ 按一形式读回欧氏空间。磁指数展开指定 $2k$ 腿，其余项在有实净流偏置时仍非负，故原比较不变。常数 $C_V$ 可随 $k$ 任意增长，取 $m$ 次根时 $k$ 固定。

将[逐级棋盘](adaptive.md#逐级棋盘)用于 $s B_m$，有
$$
   \limsup_{s\to\infty}\limsup_{m\to\infty}
        \frac{P_{h_T}(s B_m)}{m s^3}
             \le c_*\int_{(0,d)\times S^2}|F+u\,dt|^3dV .           \tag{4}
$$
说明所需改动。此处 $T$ 未必为三的整数幂，取最外一层三进立方使半宽介于 $3T,18T$，仍有 $O(1+md)$ 枚叶。各叶的归一 $C^2$ 界相同，因为圆柱表在每层有统一光滑界，跨层处为常量或平滑切口，回到欧氏叶后每阶导数只多相应逆长度。叶宽 $l$ 时量尺 $l/s$ 上的磁场仍至多 $C s^{\Delta-3}$。由[复制估计 (2)](adaptive.md#一份可任意复制的估计)，以 $\eta$ 记壁切口相对宽度，有
$$
       P_{h_T}(sB_m)
         \le\frac{c_*s^3}{(1-C\eta)^3}\int |B_m|^3 dV
                         +(1+md)o_\eta(s^3).
$$
这里用了一形式模的三次积分在共形变换下不变。右侧积分等于 $m$ 倍单层主项再加 $O(1)$，由反射窗的法向符号即得。先 $m$ 后 $s$，最后送 $\eta\downarrow0$，证得 (4)。

## 放回固定荷初级

取 $k$ 的单位标量底层向量 $\Omega_k$。由[同号磁词的非零制备](../../../ising-to-o-n/work/xy-cft/surface/positive.md#非零的纯磁测试)，可取上述一份 $V$ 使 $\langle\Omega_k,V\rangle>0$。也可由[纯磁检测](../../../ising-to-o-n/work/xy-cft/convex.md#只测纯荷词)与[底层实现](../../../ising-to-o-n/work/xy-cft/harmonic.md)得到。按谱定理，
$$
       V_b=\frac{e^{-b(D-L_k)}V}{\langle\Omega_k,V\rangle}
                          \longrightarrow\Omega_k,\qquad b\to\infty,
$$
收敛于径向反射范数，底层单重。对每个有限 $b$，$V_b$ 仍是同号非负窗的正倍数。将 (2)–(3) 用于 $V_b$，先送 $m$，便得一个只依赖 $k,F,d,u$ 的界。

为说明在中间有实流指数时仍可送 $b$，考虑这一范数所在的扩大反射空间。单点 $O_k(0)$ 具有[同一份交叉配对和反射范数](harmonic.md#互离点的识别)，所以就是 $\Omega_k$。$T_F\Omega_k$ 的反射平方有限，由[带荷的全剂量估计](sphere.md#圆球上的实净流测度)。另外 $\|T_{F^\dagger} V_b\|$ 在 $b\to\infty$ 下有界，只须对两层合成窗用同一个 $m$ 次根论证。
此处只需所有充分大的 $k$，(4) 的估计给固定 $k$ 下足够大的 $m$ 时的有限单位层界。于是
$$
   |(V_b,T_F V_b)-(\Omega_k,T_F\Omega_k)|
       \le\|V_b-\Omega_k\|
                   \big(\|T_{F^\dagger}V_b\|+\|T_F\Omega_k\|\big)
                     \longrightarrow0 .
$$
没有把形式层预设为在整个扩大空间有界。

最后，$(\Omega_k,T_F\Omega_k)=e^{-dL_k}\mathbb E_k e^{s X(F)}$。因此由 (2)–(4) 有
$$
   \limsup_{k\to\infty} k^{-3/2}\log\mathbb E_k e^{\sqrt{k}X(F)}
        \le d(l_*-u)+c_*\int_{(0,d)\times S^2}|F+u\,dt|^3\,dV .
$$
取 $u=u_*$，用 $l_*-u_*=-4\pi c_*u_*^3$，即得 (1)。固定紧支撑的窗族可用同一个 $d$ 和平移，放在两端严格留白的板内。误差一致性跟随 (4)，因为所有 $C_V$ 均已在固定 $k$ 时除去。
