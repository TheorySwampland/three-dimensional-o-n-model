# 两张平板上的单位荷与宽板费用

**研究定理，推导待复核。** 取原齐次 GG 真空，单位磁通 $J=*F/(2\pi)$。用[点阵的大偏差](../current/transport.md#结论)及[无相位限制版](../insertion/offset-array.md)。记 $A(t,B)$ 为磁密度代价，$a(b)=A(t,b e_0)$，$g(s)=G(t,s e_0)$。与 XY 比较时只在两侧都读相同的轴向费用，完整对偶不在前提内。

## 规范侧的有限形状

取 $b>0$，$Q=[0,B]^2$，$\tau>0$。在 $LQ$ 上按间距 $b^{-1/2}$ 放单位正荷平面阵列，沿轴平移 $L\tau$ 放相同的单位负荷阵列。最细格可就近取整，两表保持镜像。每枚点允许固定物理余量的移动，点间仍有共同正距。于是按 $L^{-2}$ 缩小的端面表趋于
$$
        f_{b,B,\tau}=b\mathbf1_Q(y)\,dy\,(\delta_0-\delta_\tau)(ds).
$$
同样可用任何固定厚度内具有相同弱极限、统一分离度的两张表。每个物理球内的荷量至多 $C(1+r^2)$。以 $\Xi$ 表除以无荷真空且逐枚定标后的配分比，则
$$
           \lim -L^{-3}\log\Xi[1]
                   =D_t(f_{b,B,\tau})=:C(b,B,\tau).
$$
依旧每层先取偶正方周期热力学极限，格距与 $L$ 联动任意，也可先取分离连续聚点。

对 $h_*=\inf_{q\ge1} m_q/q$，有
$$
   \boxed{\begin{aligned}
     h_* b&\le\frac{C(b,B,\tau)}{B^2\tau}\le a(b),\\
      \lim_{B/\tau\to\infty}\frac{C(b,B,\tau)}{B^2\tau}&=a(b),\\
      \lim_{B/\tau\downarrow0}\frac{C(b,B,\tau)}{B^2\tau}&=h_* b .
     \end{aligned}}                                                \tag{1}
$$
中间的商随 $\tau/B$ 不增。其中 $m_q$ 是连续单侧真空中磁荷 $q$ 的[真实点词谱底](../current/width.md#结论)。当 $b\downarrow0$，商再除以 $b$ 对**所有**形状比一致趋于 $h_*$。

直接以 $v=b e_0$ 填在柱内、外面为零给首行上界。下界用 $a(x)\ge h_*|x|$ 及[最小距离](../current/dilution.md#距离费用) $bB^2\tau$。取 $b\downarrow0$ 时 $a(b)/b\to h_*$，故得一致性。按坐标伸缩，$C(b,B,\tau)=B^3 C(b,1,\tau/B)$，只须证 $B=1$ 时的单调性及两端。对任意可行场，将时间伸长 $\lambda>1$，法向分量保持，切向分量除以 $\lambda$，在新坐标下散度恰给两张间隔为 $\lambda\tau$ 的表。因 $A$ 径向不减，费用至多为 $\lambda$ 倍，得到单调性。

## 两端的极限

先取 $\tau\downarrow0$。选 $0\le\chi\le1$，等于一于 $Q$、支在其 $\epsilon$ 邻域的光滑横向截断。取 $u\ge0$，$p_\tau(s)$ 在 $[0,\tau]$ 由零线性降至 $-u\tau$，随后用单位长度线性回到零，其它处为零。用 $\psi=p_\tau\chi$ 代入[梯度对偶式 (1)](../current/transport.md#结论)，紧支 Lipschitz 窗可先卷积。则
$$
    C(b,1,\tau)\ge b u\tau
                     -\tau\int_{\mathbb R^2}g(u\chi)\,dy
                     -O_{\epsilon,u}(\tau^2).
$$
柱长内横向梯度 $O_{\epsilon,u}(\tau)$，用 $G$ 在紧集上的 Lipschitz 性。柱外用二次上界。先除以 $\tau$ 取极限，再缩横向余地和优化 $u$，即得 $a(b)$。

再取 $\tau\to\infty$。平移 $Q$ 到原点居中。固定 $D>1$，令 $d(s)$ 在开头 $D$ 段从一线性增至 $D$，结尾 $D$ 段相反，期间恒为 $D$。把 $Q$ 上每枚 $b\,dy$ 从底到顶沿 $s\mapsto(s,d(s)y)$ 送走。在截面 $d(s)Q$ 中场为
$$
       v(s,z)=b\,d(s)^{-2}\big(1,d'(s)z/d(s)\big).
$$
在参数方格上沿曲线积分即验散度。首尾代价固定，中间每单位长度为 $D^2 a(b/D^2)$。送 $\tau\to\infty$ 再送 $D\to\infty$ 得 (1)。这一步容许通量向柱外扩散。

还有 $C(b,B,\cdot)$ 的凹性。选任一单侧连续真空，在每个有限 $L$ 用正时间轴上点表与镜像表的配对。由[真实点词转移](../current/visible.md#点词与谱底)，对相同两面图案，配分是间距的正 Laplace 变换，在任意正间距处取略小的固定留白即可。逐点常数不读间距，故取负对数给凹函数，在共同的有限个间距上用已知极限得凹性。由 (1) 连续补 $C(b,B,0)=0$。于是每面积的间距导数从 $a(b)$ 降至 $h_* b$，左右导数皆然。尤其可以只用相同两张表在不同距离的配分比。若参考间距固定为一物理长度，缩小后参考散度为零，按[散度定理](../current/transport.md#结论)，参考表本身的单位体积费用趋零。

## 与普通磁窗比较

在 XY 一侧取[宽板公式](../thermal/planar.md#结论)的假设，包括标准柱界、有限缩放质量、磁窗单位与正的分离磁二点。以同一面积、间距和面密度先取连续极限，再令 $L\to\infty$，最后送 $B/\tau\to\infty$。两侧均每面积每长度、单位荷 $1$。另对规范侧允许改用固定的观察长度 $\lambda>0$，即一份 XY 长度对应 $\lambda$ 份规范物理长度。表的总点数保持，故 GG 面密度为 $b/\lambda^2$。两份费用和一阶稀释率分别为
$$
 \begin{array}{c|c|c}
    &\text{宽板费用}&\text{除以 }b\text{ 后在 }0+\text{ 的极限}\\ \hline
    \text{XY}& I_{\rm mag}(b)& M\\
    \text{GG}& \lambda^3 a(b/\lambda^2)& \lambda h_*
 \end{array}                                                       \tag{2}
$$
其中 $M$ 为普通磁场可见谱底。两份宽板函数处处相等等价于
$$
             I_{\rm mag}^*(s)=\lambda^3 g(s/\lambda)
                           \qquad(s\in\mathbb R).
$$
若只比较一次稀释率，条件就是 $M=\lambda h_*$。若还要单位单极质量与磁场匹配，须再有 $m_1=h_*$。例如 $0<\kappa<1/8$、规范侧校准 $t=0$、充分弱的电荷，由[严格结合](../mass/binding.md#结论)，即使任取固定长度换算，这两项也不能同时成立。

当 XY 磁场尺度不变时，宽板费用恰为 $\kappa_{\rm mag}b^{3/2}$。规范侧任一固定 $t,e,\lambda$ 都不能在无界正密度列上匹配，因为[大磁密度主项](../insertion/burden.md#结论)为 $b^2/(2c_e^2\lambda)$。若改为先读各个宽板的极限，再送 $\lambda\to\infty$，则即使只对**一个**固定 $b>0$ 要求费用相等于极限值，也等价于
$$
                      a(x)\sim\kappa_{\rm mag} x^{3/2}
                                     \qquad (x\downarrow0).         \tag{3}
$$
这里 $\lambda$ 取全部正实趋于无穷。若只取稀疏的 $\lambda$，不会自动得到全实轴渐近。式 (3) 的另外两种检验是[小恒源三次和同心球远壳](../current/concentric.md#远壳的两种读数)，并迫使 $h_*=w_{t+}=0$。在[单盒预测下](../current/column.md#平面化学势)，$\kappa_{\rm mag}$ 又是[球面大荷系数](../current/stereo.md)乘 $\sqrt{4\pi}$。尚未在 GG 中证 (3)，也没有交换固定窗的红外极限与宽板极限。
