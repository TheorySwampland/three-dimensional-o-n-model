# 对两处谐波，一枚远腿就是两份位势的同一方向导数

**研究推导，待复核。** 沿用[一枚远腿的位势公式](response.md)中的 W、三维周期磁化率端点 $\beta_*$、固定 $N\ge3$、两尺度 $L\ll R$ 与实色规范。只要求 $p$ 时间纪录，不要求牛顿性。内位置 $i/L\to x$、$j/L\to y$，$x\ne y$。给 $k,h\ge1$，两个非零复零向量 $v,b$ 和任意向量 $\omega$，令
$$
                    A=(v\cdot\Phi_i)^k(b\cdot\Phi_j)^h .
$$
记 $u=v\cdot m_H(x)$、$q=b\cdot m_H(y)$，[两点位势公式](../paint/shift.md#位势的局部性)右边为
$$
       P(u,q)=\sum_{\ell=0}^{\min(k,h)}
         c_\ell(x,y;k,h)\,(v\cdot b)^\ell u^{k-\ell}q^{h-\ell}.
$$

## 结论

在任意共同子列上，对颜色在同一实超平面的复化中取值的磁窗 $H$ 有
$$
 \boxed{\quad
    \lim\langle(\omega\cdot\mathbf B) A\rangle_H
       =(\omega\cdot h_H)P(u,q)
           +(\omega\cdot v)\partial_u P(u,q)
           +(\omega\cdot b)\partial_q P(u,q).
        \quad}                                                       \tag{1}
$$
当 $H$ 任意时，若只读次数不超过 $N-1$ 的齐次部分，也可按普通极化使用。因为任意 $d\le N-1$ 根实色腿都落在某个实超平面内。没有在这里识别所有 $c_\ell$。

## 固定一个正点的换端

采用与[固定切口](kernel.md#两个尺度)相同的格点窗 $[a]_L$，$g=g_L$。令
$$
       I=\delta_i/\sqrt g,\quad J=\delta_j/\sqrt g,\quad
       W=\sqrt g\,w,\quad U=[l]_L ,
$$
其中 $l$ 固定光滑非负紧支，$(G l)(x)=1$。记 $d=W-U$。两尺度同根收敛和固定倍率换窗给
$$
                    G_{\rm lat}(I,d)\to0,\qquad q_I(d)\to0 ,
$$
$q$ 是[固定正源的型 (2)](trace.md#只用非负的固定正荷源)。这是[同号远腿](return.md)用于根 $i$ 的二阶结论。将根平移回零只需将内窗中心平移相应定标位移，平移远窗误差为 $O(L/R)$ 乘大窗。该步不需 $\rho<3/2$。

取支在 $y$ 的 $\epsilon$ 邻域的光滑非负窗 $a_\epsilon$，使
$$
                (G a_\epsilon)(y)=1,\qquad \int a_\epsilon\to0 .
$$
取光滑近似单位除以其在中心的位势即可，因为 $G$ 在原点发散。置 $V=[a_\epsilon]_L$。则 $G_{\rm lat}(V,W)+G_{\rm lat}(V,U)$ 在先送格距再送 $\epsilon\to0$ 时趋零，分别由远窗一荷趋常数及 $G l$ 局部有界。故对每个固定 $s\ge0$，
$$
                    q_{s I+V}(d)\longrightarrow0 .                 \tag{2}
$$
确实展开二次型，只含 $I$ 的部分已知。含 $V$ 的每个四点按[四枚标签交换](../../large-charge/labelexchange.md#三角不等式)逐一配对，$V$ 必须接 $W$ 或 $U$，其余因子有界。另 $q_{s I+V}(J)$ 和 $q_{s I+V}(U)$ 有界，因 $x,y$ 互离，$G_{\rm lat}(V,J)\to1$。

用[固定正源估计 (2)](trace.md#只用非负的固定正荷源)，给负标签 $\bar z_d,\bar z_J,\bar z_U$，第一种恰一枚，后两种任取固定个数。对 $(z_{sI+V})^n$ 插值取 $s$ 的系数，(2) 说明任何这种平衡表的极限均为零。于是对任意固定复 $t$，
$$
      \left\langle z_I^k\bar z_J^h\,
                    (\bar z_W-\bar z_U)
                      \exp\{t\bar z_U+z_V\}\right\rangle\to0 .      \tag{3}
$$
逐项取限可行。把 $d$ 拆开，两类荷源的所有系数取模后正负间每种二点都有界。对正负源 $p,r$ 用
$\langle e^{z_p+\bar z_r}\rangle\le e^{G_{\rm lat}(p,r)}$，由同号 Rayleigh 把正源逐根拿下。固定标签用多加一个单位的非负源控制，磁指数任意放大，得可和一致尾。实际只用一处确定正点 $I$，允许在反号点 $J$ 附近保留一份磁位势。此处不能把 $J$ 也改成正点再直接引用 (2)。

## 两种可能的系数

由[一枚远腿 (1)](response.md#结论)，只须识别去掉直接项以后的各系数。给内幂 $u^a q^c$，该系数对 $\omega$ 线性，对 $v,b$ 齐次次数分别为 $k-a,h-c$。若 $v\cdot b\ne0$，二者的张成空间非退化，固定二者的复正交群的不动向量恰为该平面。故该系数是 $\omega\cdot v,\omega\cdot b$ 的线性组合，两标量系数只依赖 $v\cdot b$，见[两点正交变换](../paint/shift.md#局部次数与两个位置)。独立缩放 $v,b$，只可能为
$$
  \begin{gathered}
        (\omega\cdot v)(v\cdot b)^\ell\, d_\ell ,
            \qquad a=k-1-\ell,\quad c=h-\ell,\\
        (\omega\cdot b)(v\cdot b)^\ell\, d'_\ell ,
            \qquad a=k-\ell,\quad c=h-1-\ell .
  \end{gathered}
$$
指数均非负，连续性给出 $v\cdot b=0$ 的情形。

取 $v=(e_1+\mathrm i e_2)/\sqrt2$、$b=\omega=\bar v$，$H=t b\,l+v a_\epsilon$。有 $u=t,q=1$，直接项系数 $\omega\cdot h_H=\int a_\epsilon$。将 (3) 除以磁源配分，此分母的极限为 $\exp(t\int a_\epsilon G l)$，送 $\epsilon$ 到零即为一。远端项由[一枚远腿的公式](response.md#结论)给出 $\sum d_\ell t^{k-1-\ell}$。普通项插入 $\bar z_U$，即对 $t$ 求导并乘回分母。分母的对数导数 $\int a_\epsilon G l$ 也趋零，故这一项给 $\partial_u P(t,1)$。可先对每个 $\epsilon$ 用有限维磁窗族的局部一致收敛再求导；取可数列 $\epsilon\downarrow0$，各系数取共同聚点。比较 $t$ 的系数得 $d_\ell=(k-\ell)c_\ell$。调换两个位置，$d'_\ell=(h-\ell)c_\ell$。即得 (1)。
