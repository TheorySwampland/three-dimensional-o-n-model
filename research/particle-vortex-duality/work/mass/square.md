# 固定正场方片也有真正的质量壳原子

**条件定理，研究推导待复核。** 同[局部原角的一荷原子](patch.md)，$R m_{\rm ax}(b_R)\to\mu>0$，此处另取临界标准柱曲率一致有界。使用[有限强度的带荷平面片](../thermal/plate.md) $K=1$，即在时间零的 $S_R=[-4R,4R]^2$ 放置外场，
$$
       V_R=\int e^{i\alpha}
                \frac{\exp\{b_R\sum_{x\in S_R}
                              \cos(\theta_{0,x}-\alpha)\}}
                     {\mathbb E\exp\{b_R\sum_{x\in S_R}
                              \cos\theta_{0,x}\}}\,
                               \frac{d\alpha}{2\pi}.
$$
对任一[有限能量联合谱](../thermal/plate.md#共同的有限能量空间) $\sigma_V$，有
$$
    \boxed{\quad
       \sigma_V\big|_{E^2-|p|^2=\mu^2}
           =\delta_{\sqrt{\mu^2+|p|^2}}(dE)\,f(p)\,d^2p,\qquad
                    f(0)\ge c>0 .
          \quad}                                                    \tag{1}
$$
$f$ 非负实解析。该下界常数可取绝对常数。这里的方片完全指定，不依赖未知层原子的向量。使用[带荷片的轴向交换子与荷跳跃](../thermal/edge.md#真正的温和交换子)时，能量投影可直接限制在这张壳上。这里只断言原子，不断言有额外间隙。

## 硬端转为固定强度

先固定格距，令 $Z=e^{i\theta}$，$H_n,m,a$ 同[真实零动量空间](patch.md#真实零横动量空间)。记
$$
          B_n=\sum_z\mathbb E[\bar V_R Z_{(n,z)}].
$$
这是 $S_R$ 上第一色外场强度 $b_R$ 时，时间 $n$ 第一色磁化的总和，由整体旋转得出。取较小片 $D=\{0,\ldots,R-1\}^2$ 全钉第一色正方向。由[整面命中 (4)](fixed.md#平面命中和全对齐)，
$$
        R\sqrt{H_{2n}}\le\sqrt2\sum_z\mathbb E_{+D} X_{(n,z)}
                         \le 6\sqrt2\, (B_{n-1}+B_n+B_{n+1})
                      \qquad(n>5R).
$$
确实删去被钉的点，其每条出边变为相邻点上强度 $b_R$ 的场。补回原点与边只增加磁化。按时间分三层，每层每点强度至多 $6b_R$，支在 $S_R$。第二式由[平行场单调与次可加](../../../ising-to-o-n/work/lee/response.md#正场与分离源)得到。这一格点比较未用柱界。

在[零横动量空间](patch.md#真实零横动量空间)用 $v,u$ 表 $V_R,Z_0$ 的向量，$T$ 为转移，$P=\mathbf1_{\{e^{-m}\}}(T)$。在每个格距 $V_R$ 是有界的，虽未必一致有界。$B_n=[v,T^n u]$，上式乘 $e^{mn}$ 送 $n\to\infty$ 即得
$$
           R\sqrt a\le 6\sqrt2(1+2\cosh m)[v,Pu].
$$
因 $\|Pu\|=\sqrt a>0$ 且 $m\to0$，$\|Pv\|\ge cR$。故
$$
             \sum_z\mathbb E[\bar V_R\tau_{(n,z)}V_R]
                              \ge c^2R^2 e^{-mn}                    \tag{2}
$$
对全部 $n\ge0$ 同时成立。

## 真实时间涂抹后切出质量段

令 $C(t,x)=\int e^{-tE+i x\cdot p}d\sigma_V$。正时间两点的紧集一致极限由[带间增长 (4)](../thermal/plate.md#共同的有限能量空间)给出。格点在 $|z|_\infty>12R$ 时，沿实现最大距离的空间轴读转移，在两端各距片中心 $5R$ 的位置作反射准备。每份反射平方至多为常数，因互离两片的联合增压由[正场混合增量](../shell/wire.md#仅两片有场时的比较)控制。中间余有 $|z|_\infty-10R$ 步的带隙传播。故 (2) 传至
$$
       g_t(p)=\frac1{(2\pi)^2}\int e^{-i x\cdot p}C(t,x)\,d^2x,
                    \qquad g_t(0)\ge c'\,e^{-\mu t}\quad(t>0).
$$
这是 $\int e^{-tE}d\sigma_V$ 的连续密度。

$\sigma_V$ 本身可有无限总质量。用[平面片真空交换子 (3)](../thermal/orbit.md#单片的真空交换子)，对任意充分短的实偶、非负、积分一的紧支 Gevrey 窗 $v$，其阶数在 $(1,3/2)$，测度
$$
                          d\nu=|\widehat v(E)|^2 d\sigma_V
$$
有限且满足[有界尺寸局域性 (1)](shell.md#条件和结论)。固定任意 $D>1$，取窗足够短使 $|\widehat v|\ge1/2$ 于 $[0,\sqrt{(\mu+1)^2+D^2}]$。由[质量窗动量密度](shell.md)在 $|p|<D$ 得 $\nu$ 的壳上密度实解析，除以 $|\widehat v(\sqrt{\mu^2+|p|^2})|^2$ 得 $\sigma_V$ 的壳上密度 $f$。各 $D$ 的结果在重合区一致。

按[从零动量读出原子](patch.md#从零动量读到真正的质量壳)，取 $w_t=\mathbf1_{[\mu,\mu+1]} e^{-t(m_*-\mu)}$，其中 $m_*=\sqrt{E^2-|p|^2}$。对 $|p|<D$ 及 $t\ge1$，有
$$
            e^{\mu t}g_t(p)\le4 f^{\,\nu}_{w_t}(p)
                           + e^{\mu t-(t-1)(\mu+1)}g_1(p).
$$
在零点送 $t\to\infty$，$f(0)\ge c'/4$，证明 (1)。同一高斯换元给出
$$
           t e^{\mu t} C(t,\sqrt t\,x)
                        \longrightarrow
                              2\pi\mu f(0)e^{-\mu |x|^2/2}
$$
在全部 $x$ 上一致。高能余项此处保留一单位传播用 $C(1,0)<\infty$，紧段上仍以 $4\nu$ 支配。

特别地，对 $0<a\le\mu\le A$，有 $d_0,c_0>0$ 可只依赖该质量段和柱界，使
$$
                \sigma_V\{m_*=\mu,\ |p|<d\}\ge c_0d^2
                                       \qquad(0<d<d_0).
$$
这是零点下界与 (2) 号[动量一致导数界](shell.md#条件和结论)的直接推论。此处取同一实时间窗，其范数由片的带间增长统一控制。相比[小动量正谱 (2)](../thermal/single.md#同时取小动量和小能窗)，这里要求 $\mu$ 严格为正。
