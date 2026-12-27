# 宽纪录内二荷二点离开上界的幂次和尺度

**研究推导，待复核。** 采用[近对反射估计](offset.md#结论)的三维最近邻零场单位球面模型、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)原温度周期热力学极限、W 和 $3/2<\rho<2$ 宽二荷纪录的分离极限。归一为 $G(e_1)=K(e_1)=1$。写 $r=|v|>0,\ a=G(v)$。有
$$
 \boxed{\qquad
       \Delta(v)=4\alpha^2 a^2-K(v)
                    \ \gtrsim_\epsilon\ a^{1+2(2-\rho)/(\rho(1+\rho))-\epsilon}
                    \qquad(r\downarrow0,\ \epsilon>0).
       \qquad}                                                      \tag{1}
$$
另外，固定 $\rho<s<2$。有一组二进壳 $2^{-j-1}\le r\le2^{-j}$，其指标在正整数中的下密度至少 $(s-\rho)/(s-1)$，在全部这些壳中
$$
                 \boxed{\quad \Delta(v)\gtrsim_s a^2 .\quad}        \tag{2}
$$
两式均不需要 $K$ 径向。结论允许余核 $K-2\alpha^2G^2$ 非零。

## 一份距离可调的 Walsh 测试

取 $0<\ell\le 1/4$，先令 $r\le\ell/16$。取真面为时间零面，$x=(\ell,0,0)$，$y=x+v$，记
$$
     h=G(3\ell/2),\qquad
     J(\ell)=\sup_{0<t\le\ell}(t/\ell)^s G(t).
$$
$G$ 是正 Yukawa 混合，$tG(t)$ 递减。故全部近点之间的镜距磁核至多 $h$，且
$$
       c/\ell\le h\le G(\ell)\le J(\ell)\lesssim\ell^{-\rho},
         \qquad h/a\le r/\ell .
$$
末个增长上界由[普通增长 (1)](../twoplane/regular.md#结论)传下。

选不同的颜色轴 $e,j$，取 $D=\operatorname{Re}B=((s^e)^2-(s^j)^2)/b_R$。在正侧时间 $\ell/4$ 的格层上，取横向半径至多 $\ell/16$ 的光滑概率窗 $f$，按同一形状缩放，格点离散归一。记 $U_R$ 为对 $D$ 的该窗读数。用[单轴 Walsh 变换 (2)](../fock/walsh.md#只变换一根轴)，纵轴取 $e$，其预测记作 $\nu$。按先柱宽再格距的次序，对于任意充分大的固定偶数 $p$，
$$
                \limsup_R\|\nu U_R\|_p\le C_{p,s}J(\ell).            \tag{3}
$$
确实，取 $l=\lfloor\ell R\rfloor$，在格点使用
$$
          A_l=\sup_{1\le k\le l}(k/l)^s b_k .
$$
对固定 $\ell$，有 $\limsup_R A_l/b_R\lesssim J(\ell)$。其中 $k/R\downarrow0$ 的贡献趋零，因为 $s>\rho$，在其余紧区间直接用二荷分离收敛和 $\sqrt K\le 2\alpha G$。在[单层实权估计](../frame/layer.md#单层内的实权)把尺度取为 $l$，逐腿上界用 $b_k\le A_l(l/k)^s$，离散窗的二范数为 $O(1/l)$。再用[Walsh 预测 (3)](../fock/walsh.md#同一枚二荷作测试)的多层矩论证，传播约 $l/4$ 步即得 (3)。此处 $s-1<1-1/p$，$p$ 可任意增大。所用层矩只涉及与变换交换的对角乘子。

## 平均正部的定量界

令
$$
 F_R=\operatorname{Re}\left\{\frac{B(x)\bar B(y)-4\alpha^2a^2}{a}
                    -8\alpha^2[P(x)\bar P(y)-a]\right\}
                      -2\alpha[D(x)+D(y)] ,
      \qquad z=\frac{\Delta(v)}{ah}.
$$
有
$$
 \begin{aligned}
     \limsup_R\|\nu F_R\|_2 &\lesssim h(1+z),\\
     \limsup_R\|\nu F_R\|_1 &\lesssim h\left(z+h/a+r^2/\ell^2\right).
 \end{aligned}                                                       \tag{4}
$$
第一行对中心化二荷对用[近对反射估计 (1)](offset.md#结论)，除以 $a$ 后至多 $Ch\sqrt{1+z}$。均值差为 $-hz$。中心化的磁对只剩跨面配对，另两枚单点只需镜距二点。

第二行用[单轴实根四次式](../fock/walsh.md#每个偶指标上的实根性)。固定两点，对如下预测取任意共同分布聚点，
$$
    H=\nu[P(x)\bar P(y)],\qquad b=\nu[B(x)+\bar B(y)],\qquad
    m=\nu[P(x)+\bar P(y)] .
$$
[卫星极限及四根平方和](last.md#只用根的平方和)给出聚点中
$$
      \nu F\le 4\alpha^2|m|^2+
        \frac{\alpha^2}{a}
               \left[2(H-a)+\frac b{2\alpha}+|m|^2\right]^2 .        \tag{5}
$$
这一步只用含磁腿的分离连通式，不要求任何饱和。按反射内积，$\|H-a\|_2+\|b\|_2\lesssim h$。

由于纵轴奇次预测为零，$m$ 是第 $j$ 轴在两点的预测差乘 $\mathrm i/\sqrt{g_R}$ 所得的极限。它是纯虚高斯，且
$$
 \mathbb E|m|^2
    =\tfrac12[G(x-\theta x)+G(y-\theta y)-2G(x-\theta y)]
                       \lesssim (r/\ell)^2 h .
$$
高斯性在 Walsh 基也成立。确实第 $j$ 轴自旋的乘法与该变换交换，所以这根轴的整个时序律仍为物理律。对严格正侧的光滑磁窗和其反射窗，在 Walsh 正转移链上给定零层时，二者条件独立同分布。因联合极限为高斯，[条件高斯 (1)](../positive/mirror.md#一对条件独立样本)给窗预测的高斯性。再由镜距二点的连续性，以光滑窗在二阶范数中逼近点预测。上式末步对 $G$ 作两阶 Taylor 估计，一次项相消。在距原点至少 $7\ell/4$ 处二阶导数至多 $C\ell^{-2}G(3\ell/2)$，直接对每个 Yukawa 核求导并用所留的距离吸收质量因子。

因此 (5) 正部均值至多 $C[(r/\ell)^2 h+h^2/a]$。传回原预测的正部均值只须固定 $\ell,v$ 时 (4) 第一行的一致二阶上界。再用均值趋于 $-hz$，即得第二行。

## 与同一对角二荷作内积

Walsh 预测的跨面内积保持原值，因为 $U_R$ 在纵轴反号下为偶。$F_R$ 中的实部在交换第 $e,j$ 轴时不变，与 $U_R$ 的内积严格为零。于是
$$
 \lim_R\mathbb E[(\nu F_R)(\nu U_R)]
       =-\alpha\int
             [K(x-\theta w)+K(y-\theta w)] f(w)\,d^2w
       \le -c h^2 .
$$
这里 $w$ 的时间为 $\ell/4$，两段镜距不超过 $3\ell/2$，所以下界只需 $K\ge2\alpha^2G^2$。这一计算不含三点未知项。

以 $p$ 和 $p/(p-1)$ 用 Hölder，在 (4) 两行之间插值，得到
$$
     h^2\lesssim_{p,s} J(\ell)\,h
        \left(z+h/a+r^2/\ell^2\right)^{1-2/p}(1+z)^{2/p}.
$$
令 $\tau=p/(p-2)$。在 $z\le1$ 时直接移项，$z>1$ 时用 $h\le J(\ell)$，得到统一形式
$$
 \boxed{\quad
      \frac{\Delta(v)}{ah}+\frac ha+\frac{r^2}{\ell^2}
                   \gtrsim_{p,s}\left(\frac{h}{J(\ell)}\right)^\tau .
       \quad}                                                       \tag{6}
$$

## 取尺度

先证 (1)。令 $d=1+(\rho-1)\tau$，取 $p$ 足够大使 $\rho<d<2$，选
$$
                \ell=L a^{-2/[\rho(1+d)]}.
$$
由宽纪录上界 $r\lesssim a^{-1/\rho}$，故 $r/\ell\to0$。要将 (6) 左边后两项吸收，估计
$$
 \begin{aligned}
     \frac h a \left(\frac{J(\ell)}h\right)^\tau
                  &\lesssim a^{-1}\ell^{-d}=o(1),\\
     \frac{r^2}{\ell^2}\left(\frac{J(\ell)}h\right)^\tau
                  &\lesssim a^{-2/\rho}\ell^{-1-d}= L^{-1-d}.
 \end{aligned}
$$
首行用 $2d<\rho(1+d)$。固定充分大 $L$ 后即得
$$
            \Delta(v)\gtrsim a\,h(h/J(\ell))^\tau
                \gtrsim a\,\ell^{d-2}
                \asymp a^{1+2(2-d)/[\rho(1+d)]}.
$$
允许取任意充分大的固定 $p$，故得 (1)。若在某列上 $r\lesssim a^{-(1+\rho)/(2\rho)}$，可改取 $\ell=L a^{-1/d}$，两项分别至多 $O(L^{-d})$ 及 $O(L^{-1-d})$，从而在该列得到较强的 $\Delta\gtrsim_\epsilon a^{2/\rho-\epsilon}$。

现在取二进 $\ell=2^{-i}$，在所有 $k\ge i$ 中有
$$
                 2^{-ks}G(2^{-k})\le2^{-is}G(2^{-i}).
$$
对这些 $i$，单调性给 $J(\ell)\lesssim_s G(\ell)$。又 $G$ 对数凸，故
$h\ge G(\ell)^2/G(\ell/2)\gtrsim_s G(\ell)$。先固定 $p$，再取充分小的二进常数 $c>0$。只要 $r\le c\ell$，由 (6) 和 $h/a\le r/\ell$ 即得
$$
                   \Delta(v)\gtrsim_s a\, G(\ell).                 \tag{7}
$$
在 $c\ell/2\le r\le c\ell$ 上又有 $a\lesssim_{s,c}G(\ell)$，于是成立 (2)。

最后令 $M_i=\max_{k\ge i}2^{-ks}G(2^{-k})$。最大值存在且 $M_i\lesssim2^{-(s-\rho)i}$。只有上述合格 $i$ 才可能 $M_i>M_{i+1}$，且总有 $M_i/M_{i+1}\le 2^{s-1}$，因为 $tG(t)$ 递减。对数求和即得所述下密度，指标平移固定整数不变。这里选的是已经取得的连续核内部尺度，不交换格距和内半径极限。
