# 点单极的两侧能量代价

**研究推导，待复核。** 沿[交替荷串的短时间范数](alternating.md#点单极板的短时间范数)，在同一连续点词空间的全部扇区直和上工作。固定非零整数 $l$，记
$$
     M=\mathcal M_l(x),\qquad A=\pi l^2/e^2,\quad
     \Delta=\Delta_l,\qquad C(u,v)=e^{-uH}M e^{-vH}.
$$
这里 $M$ 用[正时间定标及有限能带的型](sandwich.md#结论)。下文允许两端的正时间趋零速度不同。$\Pi_E=\mathbf1_{[0,E]}(H)$。

## 不同的两段传播

定义对称函数
$$
   \Phi(u,v)=\frac A4
     \sum_{n=0}^{\infty}\left(
           \frac1{n(u+v)+u}+\frac1{n(u+v)+v}
                                 -\frac2{(n+1)(u+v)}\right).
$$
对任意 $u,v>0$ 有
$$
          \boxed{\quad
         \lim_{r\downarrow0}r\log\|C(ru,rv)\|=\Phi(u,v).
                 \quad}                                           \tag{1}
$$
特别 $\Phi(u,u)=A\log2/(2u)$。还存在 $c,C,v_0>0$ 使
$$
          \|C(u,v)\|\le C u^{-\Delta}
                    \exp\{A/(4u)+A/(4v)-c/v\},
                       \qquad 0<u\le v\le v_0.                    \tag{2}
$$
反向次序交换 $u,v$。这里对 $\log(1/u)$ 的系数保留了准确的 $\Delta$。

在 $(C(u,v)^*C(u,v))^{K/2}$ 中按时间读 $K$ 枚点，$K$ 取正偶数，连续间距轮流为 $2u,2v$，首末间距均为 $2u$，$K$ 枚以外的两段为 $v$。设点时间为 $t_i$，定义
$$
            E_K(u,v)=A\sum_{1\le i<j\le K}
                            \frac{(-1)^{j-i+1}}{t_j-t_i}.
$$
先取 $u\le v$。按[端部截断 (13)](alternating.md#交替荷串的两个端部)，用 $K$ 枚作一盒，盒界沿两端再留 $v/2$，横向尺度 $K v$，有
$$
                  \frac{E(q)-E^\chi}{2c_N}\le C_l/v               \tag{3}
$$
且此处 $C_l$ 与 $K,u,v$ 无关，$c_N=g_N^2/(4\pi^2)$。确实 (14) 中每一对的差只沿两点间的线段求和，间距再短各段仍不重叠，故原证以 $v$ 作长度单位逐字适用。总长度加外余量在 $K v$ 的常数倍之间。盒内允许合点，故该页[乘积上界 (3)](alternating.md#单盒测量的目标)的 $\omega_K(v)=o_K(1/v)$ 一致于 $0<u\le v$。

先说明定标中回路项。把盒内点两两按 $2u$ 配对，不同对之间的距离至少 $2v$。拆成各对后，至 $(v/\epsilon)^2$ 步的根点和所付交叉误差在总对数中至多 $C_K$，因为[逐对的交叉界](chess.md#从八胞回到全格)在各对之内无需最小间隙。更长的段对整表与各对分别用中性、物理直径至多 $C_K v$，仍只付 $C_K$。所以固定 $u,v$ 送格距后
$$
        K\big(\Delta\log(1/\epsilon)+b[l]\big)-\mathcal D(q)
                 =K\Delta\log(1/u)+O_K(1)+o_N(1).
$$
这里用每对自身的[两点有限部](../lattice/point.md#真空一条带荷腿)，$o_N(1)$ 只在每个固定的 $u,v$ 下消去。

取 $K$ 为二次幂。重复 $C(u,v)$ 和其反射，每 $K$ 枚开一盒，盒间间隔为 $v$。用[长串取根](alternating.md#取根和极限)，横向复制的第二行与第一行各付相同的代价，故
$$
     \log\|C(u,v)\|
           \le K^{-1} E_K(u,v)+\Delta\log(1/u)
                      +C_K+C_l/(K v)+\omega_K(v)/K .               \tag{4}
$$
$u,v$ 取最近格距时两段均按半整数格步取。极限只控制连续算子，故允许先在每个 $u,v$ 下取充分细的格距。反向用真空对整条 $K$ 点串的期望，在 $u,v$ 同比例缩小时有
$$
       \liminf_{r\downarrow0}r\log\|C(ru,rv)\|\ge K^{-1} E_K(u,v).
$$

对固定 $u,v$，一枚点右边的距离按奇偶项分组。若下一段为 $2u$，每两项之和为
$$
       \frac1{2(n(u+v)+u)}-\frac1{2(n+1)(u+v)},\qquad n\ge0.
$$
另一种起始点交换 $u,v$。相邻项分组后的尾为 $O_{u,v}(1/n)$，余下单项也满足同阶界。两种起始点各占一半，故 $K^{-1}E_K(u,v)\to\Phi(u,v)$。由 (4) 和反向界先缩时间再送 $K$，得 (1)。$u>v$ 可用伴随及反号荷。

为证 (2)，在每枚点右边的和中单列最近邻一项，后面的负正项依次配对，均不正。当首段为 $2v$ 且右边还有三枚点时，第二、三项之和为
$$
          -\frac1{2(u+v)}+\frac1{2(u+2v)}
                                  \le-\frac1{12v}.
$$
$K\ge8$ 时至少 $K/4$ 个起点满足此条件。故
$$
        K^{-1} E_K(u,v)
                    \le A/(4u)+A/(4v)-A/(48v).
$$
先固定足够大的 $K$ 吸收 (4) 中 $C_l/(Kv)$，再取 $v_0$ 足够小吸收 $\omega_K(v)/K$。这给统一的严格改进 (2)。不能在这里先令 $u/v$ 固定再取无穷串。

## 两个增长的能带

对任意 $R,S>0$ 有
$$
   \boxed{\quad
        \lim_{L\to\infty}L^{-1/2}\log\|\Pi_{L R} M\Pi_{L S}\|
              =\inf_{u,v>0}\{\Phi(u,v)+uR+vS\}.
   \quad}                                                          \tag{5}
$$
当 $R=S$ 时右端为 $2\sqrt{A R\log2}$。

右端目标在内点有极小值。确实 $\Phi$ 的各项非负，真空下界还给
$\Phi(u,v)\ge A/(4\min(u,v))$，取真空作右输入及对伴随作同样选择即可。级数在内区光滑，逐项各阶导数在紧集上有 $O_j((1+n)^{-2})$ 上界，按相邻分母作一次差即得。又 $\Phi$ 为凸函数。对每个 $r>0$，在两组正时间之间作复线性插值，虚部只给两端的酉时间平移，故三线不等式给对数范数凸性，再用 (1) 传递。$R=S$ 的极小值可由交换对称及凸性限制在 $u=v$，一元最小化给所述数值。

令 $r=L^{-1/2}$。对截能后的两端恢复传播，只付 $e^{(uR+vS)/r}$，给 (5) 上界。为得下界，在稍小的能带 $R'=(1-\delta)R,\ S'=(1-\delta)S$，$0<\delta<1$，取右端的极小点 $u,v$，此时 $\partial_u\Phi=-R'$，$\partial_v\Phi=-S'$。取 $0<\eta<\min(\delta R,\delta S,R',S')$。在输出端舍去
$$
                 H\ge (R'+\eta)/r^2
$$
的部分，所舍算子的范数至多
$e^{-b(R'+\eta)/r}\|C(r(u-b),rv)\|$，$b>0$ 充分小。对数乘 $r$ 后由 (1) 及导数关系，极限上界严格小于 $\Phi(u,v)$。舍去 $H\le(R'-\eta)/r^2$ 用 $u+b$ 同理，输入端用 $v\pm b$。故两端都限在上述窗口后，范数仍至少为原来的 $1-o(1)$ 倍。在两端窗口内，传播至多各为 $e^{-u(R'-\eta)/r}$ 及 $e^{-v(S'-\eta)/r}$。除去它们给下界 $\Phi(u,v)+u(R'-\eta)+v(S'-\eta)$。先送 $\eta\to0$，再令 $\delta\to0$，极小值按同比例缩放乘 $\sqrt{1-\delta}$，遂得 (5)。

## 两边同时加权

对 $p,\lambda\in\mathbb R$，写
$$
      W_{p,\lambda}=(1+H)^{-p}e^{-\lambda\sqrt H},\qquad
      \mathcal I=\{(p,\lambda):\
          \lambda>\sqrt A\ \text{或}\
          \lambda=\sqrt A,\ 2p>\Delta+1/4\}.
$$
则
$$
   \boxed{\quad
       W_{p,\lambda} M W_{q,\mu}\ \text{有界}
                    \quad\Longleftrightarrow\quad
        (p,\lambda),(q,\mu)\in\mathcal I .
   \quad}                                                          \tag{6}
$$
先在两个有限能带上读取。充分条件下两端截断可按算子范数去掉。必要性由[真空腿临界权](sandwich.md#一侧撤到零时的临界能量权)用于 $M$ 及其伴随立即得到。

将频谱按 $j^2\le\sqrt H<(j+1)^2$ 分割，记相应投影为 $P_j$。在输出 $j$、输入 $k$ 且 $j\ge k$ 均充分大时，选
$$
             u=\frac{\sqrt A}{2j^2},\qquad v=\frac{\sqrt A}{2k^2}.
$$
在第一带中
$$
      uE-\sqrt{A E}+A/(4u)=u(\sqrt E-j^2)^2\le C ,
$$
第二带同理。于是 (2) 给
$$
   \|P_j W_{p,\lambda} M W_{q,\mu}P_k\|
      \le C j^{2\Delta-4p} k^{-4q}
                 \exp\{-c' k^2-(\lambda-\sqrt A)j^2\}.
$$
对有界的 $k$ ，固定 $v=v_0$ 再让 $j$ 充分大，仍有同阶上界，将 $k$ 的因子改为常数。反向用伴随。按 $\mathcal I$ 的条件，所有块范数的平方可和。把向量各频带的范数列放在 $\ell^2$，以这些块范数构成的数值矩阵作上界，故尾在算子范数趋零。不需要各带内的有限重数，也没有声称原算子为 Hilbert–Schmidt 算子。
