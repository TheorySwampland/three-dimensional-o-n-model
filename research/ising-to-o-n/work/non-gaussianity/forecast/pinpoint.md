# 一枚真点与三个球质量窗

**研究推导，待复核。** 三维最近邻零场，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md#定理)先取周期极限。用 W、$3/2<\rho<2$ 的宽二荷纪录、[球质量窗](thin.md#结论)及[任意末点](site.md#结论)的格点单位。以下 $S_R$ 不除以 $\eta^4$。

## 结论

固定 $3\rho/2<\sigma\le3$，在任意固定内紧集上取实格点窗，有
$$
   \boxed{\qquad
      |S_R(f,g;h,k)|\lesssim\eta^4
                      [f]_\sigma[g]_\sigma[h]_\sigma
                                  \int |k|\,d\mu .
         \qquad}                                                     \tag{1}
$$
末点可取 $k=n\mathbf1_{\{i\}}$。四个位置中哪一枚取为末点均可，适用于真实四阶累积量的任意颜色。前三份窗没有逐点高度的额外截断。例如以体积测度计，它们的 $L^{3/(3-\sigma)}$ 范数也可代替球质量费用。

对非负 $u,k$ 记
$$
            D_k(u)=\eta^{-4} S_R(u,u;u,k),\qquad
                              H_k(u)=D_k(u)^{1/3}.
$$
由[固定第四端 (2)](spread.md#固定第四端)的有限图比较，只须证 $H_k(u)\lesssim1$ 于 $k=n\mathbf1_{\{i\}},[u]_\sigma\le1$。该比较也给任意多项和的 $H_k$ 至多为各项 $H_k$ 之和乘一个固定常数。所需异轴符号正是在这一步及下节的 (2) 中用到。

## 可随窗改变的报告

先证对 $[u]_\sigma\le1$ 及任意非负测试 $k$，
$$
             D_k(u)\lesssim
                    \int k\,d\mu+\eta^c\|k/(1+u)\|_\infty           \tag{2}
$$
其中 $c>0$ 固定。取报告基底 $w=1+u$，则 $e=d_R(w)^{1/4}\asymp\eta$，由[球质量界 (1)](thin.md#结论)。所以可以直接用[加权的一步报告](thin.md#小步与首次达到门槛)，后验条件四阶与逆变换前误差是 $O(\eta^{4+a_0})$，允许原密度逐格模为 $Cw$。

具体沿[任意末点的吸收](site.md#先保留一个小的最大模误差)，先给 $u$ 乘一个固定的小正常数，使 $Ku\le Ka$，$a$ 取固定光滑宏观窗。仍给一根横色加精度 $V=su/(Ka-sKu)$，$s$ 小到满足上述一步的要求。记 $b=(I-(I+V K)^{-1})k$，则同一处的 (3) 给
$$
       \int |b|\,d\mu\lesssim s\int k\,d\mu,\qquad
                 \|b/w\|_\infty\lesssim s\|k/w\|_\infty ,
$$
因为 $\|Kw\|_\infty$ 一致有界。故两列逆变换后模上界分别为 $Cw,Cw\|k/w\|_\infty$。于是该处的 (4) 中误差变为 $C\eta^{a_0}\|k/w\|_\infty$。直接按同一证明取上确界，得到 (2)，此时不需将带权范数放大成无权的最大模。恢复 $u$ 的固定倍数不影响结论。

## 以体窗读真点

以下用一个固定次数的插值事实。设 $[u]_\sigma\le C$，$u$ 的支撑到 $i$ 的距离至少 $r$，$r$ 用缩放坐标。取 $s<r$，用 $k_i=n\mathbf1_{\{i\}}$ 记真点。

1. 若 $r=\eta^\delta,\ s=\eta^\gamma$，$0<\delta<\gamma<1/4$，任给固定 $A>0$，存在密度 $b$，$\|b\|_\infty\le C s^{-3},\ \int |b|\,d\mu\le C$，使
   $$
             D_{k_i}(u)\le D_{|b|}(u)+O(\eta^{-4}\eta^A).
                                                                     \tag{3}
   $$
2. 若 $r\le\eta^\delta$，$s=r^{1+\alpha}$，$\alpha>0$ 固定，则同样有
   $$
             D_{k_i}(u)\le D_{|b|}(u)+O(\eta^{-4} r^A).             \tag{4}
   $$
   这里允许 $R s$ 有界。

说明这一步的独立性。[固定阶格点读值](spaced.md#固定阶的插值)只须在一枚待移动点周围有间隙。将其余三根体窗拆入边长 $c r$ 的格盒，项数至多 $C r^{-C}$。移开投影碰撞，再移回待动点时，真实矩及反射矩只用到体窗的球质量上界，见[改变积分权后的空带计算](thin.md#大圆与格胞读值)。各体窗平移或反射后按逐壳积分控制二点，所有需要的原始矩仍至多 $C r^{-C}$。

详细地，在第一种情形把小参数取为 $\eta$，在第二种情形取为 $r^B$，其中 $B>4(1+\alpha)$。于是第二种的间隙和插值宽度正好是新小参数的 $1/B,(1+\alpha)/B$ 次幂。原插值证明在这里仅用到空带能容纳对数个节点及每轴读值区间能容纳所需固定次数的节点。后者若不满足，直接取 $b=k_i$，此时 $R s$ 有固定上界，$\|k_i\|_\infty\le C s^{-3}$。否则第二种情形 $R r\ge c r^{-\alpha}$，足以容纳对数个节点。第一种情形则直接用[主窗下界 (2)](spaced.md#结论)。故可对未除 $\eta^4$ 的读数取所需精度的固定次数逼近。再按三个坐标在边长约 $R s$ 的格盒上用[投影核读起点](many.md#用体窗读点值)，每点权的绝对值至多 $C(R s)^{-3}$，绝对和至多 $C$，支在略大的内紧集中。换为密度，因 $D_k(u)$ 对 $k$ 是正泛函，可以取绝对值，即得 (3)、(4)。

## 余下各壳也保留同一因子

固定 $0<\delta<\gamma<\min(c/4,1/4)$。对 $u$ 在离 $i$ 至少 $\eta^\delta$ 处的部分，用 (3) 再用 (2) 给 $D_{k_i}\lesssim1$。现在取 $3\rho/2<\sigma'<\sigma$，固定小 $\alpha>0$ 使
$$
                      \kappa=3(\sigma-\sigma')-\alpha\sigma'>0 .
$$
对余下的部分按到 $i$ 的距离取二进壳，当前壳 $r\le|x-i|_\infty/R<2r$ 上的窗记为 $u_r$，取 $s=r^{1+\alpha}$。由球质量条件
$$
         [u_r]_{\sigma'}\lesssim r^{\sigma-\sigma'},\qquad
                     \int u_r\,d\mu\lesssim r^\sigma.
$$
(4) 的密度有 $[b]_{\sigma'}\lesssim s^{-\sigma'}$，用总质量和最大模在 $s$ 处分开即可。因此
$$
       z=r^{-(\sigma-\sigma')}u_r+s^{\sigma'}|b|
               \quad\text{满足}\quad [z]_{\sigma'}\lesssim1,\quad
                              \int z\,d\mu\lesssim r^{\sigma'} .
$$
按[平移打包的一次质量 (1)](pack.md#结论)及[非负窗的四阶比较 (2)](pack.md#亏损超可加)，
$$
        D_{|b|}(u_r)
            \lesssim \eta^{-4}r^{3(\sigma-\sigma')}s^{-\sigma'}d_R(z)
            \lesssim r^{3(\sigma-\sigma')}(r/s)^{\sigma'}=r^\kappa .
$$
取 $A>4/\delta+\kappa$，(4) 的误差也至多 $C r^\kappa$，因为 $r\le\eta^\delta$。最后在 $i$ 自身的一格取 $r=1/R$、$b=k_i$，不作插值，上段仍成立。对全部壳求 $H_{k_i}$ 的和只付 $\sum_r O(r^{\kappa/3})$，加上远处的一项即证 (1)。
