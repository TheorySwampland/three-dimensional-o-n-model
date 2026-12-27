# 最低荷在整侧的相对熵也只付一次底能

**伸缩不动磁聚点上的研究推导，待复核。** 固定实际出现的非平凡荷 $\chi$，底能为 $d_\chi$。按[内盘上的正转移](../clock/palm.md#盘内的试验)，选有界非零保正制备 $Z\in M_1$，荷为 $\chi$，范数至多一，记其向内缩到半径 $r$ 的像为 $Z_r$，$B=J_1 Z J_1\in M_1'$。$B$ 保正且荷为 $\bar\chi$。令
$$
              A_r=B Z_r,\qquad m_r=\omega(A_r),\qquad t=\log(1/r).
$$
由[正制备的非零底投影](../oddgain/faithful.md#结论)及底能公式，$0<c_Z e^{-td_\chi}\le m_r\le C_Z e^{-td_\chi}$。

用 $p$ 表普通磁场真空概率，$p_\Pi$ 是时零磁角律。实际转移有正侧和负侧两份边缘 $\lambda_r^\pm$，各自可以读**整面及整份同侧半空间**的磁记录。分别在两侧的真空律上，它们的密度为
$$
       L_r^+=v_r^+/m_r,\qquad L_r^-=v_r^-/m_r,\qquad
           v_r^+=A_r\Omega,\quad v_r^-=A_r^*\Omega .                \tag{1}
$$
这里用磁空间的 $L^2(p_\Pi)$ 图。两向量在磁空间内，因为总荷为一；物理正锥在该空间上给普通的非负函数。两侧约定由谁在切口的左槽决定。给定各自的整面，半空间再按普通磁真空取样。这也正是用[两槽原式 (3)](../oddgain/source.md#对任意强度保持同一条带)在同一侧加有界磁效果的配对，先用有限层及磁面乘子，再用条件期望扩张即可。

## 条件二阶预算

以 $C$ 为任一份时零共同读数，其全部指标乘子与 $A_r$ 及伴随交换。可取内外盘间整道共同开环或其中任意部分。令 $D_\pm$ 为 (1) 相对本侧真空的相对熵，$D_C$ 为共同边缘相对其普通律的相对熵。两侧的共同边缘相同。则
$$
 \boxed{\quad
       D_C\le D_\pm\le 2\log(1/m_r)-D_C .
       \quad}                                                       \tag{2}
$$
事实上对任意共同事件 $E$，
$$
       \|\mathbf1_E v_r^\pm\|_2^2
                              \le \|\mathbf1_E\Omega\|_2^2=p(E).
$$
所以给定 $C$ 后，$E_p[(v_r^\pm)^2\mid C]\le1$，而一阶条件均值均为 $w=E_p[v_r^+\mid C]$。在 $\lambda_r^\pm$ 下 $w>0$ 几乎处处。由链式公式及条件 Jensen，
$$
 \begin{aligned}
         D_\pm-D_C
          &=E_{\lambda_r^\pm}\log(v_r^\pm/w)\\
          &\le E_{\lambda_r^\pm}\log
                       \frac{E_p[(v_r^\pm)^2\mid C]}{w^2}
             \le 2\log(1/m_r)-2D_C .
 \end{aligned}
$$
在任意 $C$ 下均不需增加端点的个数或另换制备。特别对任意本侧测试事件 $F$ 和任意共同事件 $E$，
$$
         \lambda_r^\pm(F\cap E)
                          \le m_r^{-1}\sqrt{p(F\cap E)p(E)}.        \tag{3}
$$

## 最低非平凡荷

现令 $d=\min_{\tau\ne1}d_\tau$ 并取 $d_\chi=d$，$C_r$ 为两端之间的全部共同开环。则
$$
 \boxed{\quad
      D_{C_r}=d t+o(t),\qquad D_\pm=d t+o(t),\qquad
      D_\pm-D_{C_r}=o(t).
        \quad}                                                      \tag{4}
$$
并且
$$
           \frac{\log L_r^\pm}{t}\longrightarrow d,\qquad
           \frac{\log E_p[L_r^\pm\mid C_r]}{t}\longrightarrow d
                          \quad\text{在 }\lambda_r^\pm\text{ 下 }L^1 .
                                                                    \tag{5}
$$
(4) 最后一式还给定共同开环后的整侧条件相对熵在转移律下的平均。把整侧换为任意同时保留 $C_r$ 的中间读数，结论仍成立。

确实，固定 $0<\alpha<1/2$，在两端各空出 $\alpha t+O(1)$，只读中间固定倍率的完整角环词。按[最低层熵率 (1)](../oddgain/classify.md#结论)、[共同词似然及总变差传递 (1)、(3)](../clock/rate.md#观察和结论)，对每个 $\epsilon>0$，有共同事件 $E_r$，满足
$$
       \lambda_r^\pm(E_r)\to1,\qquad
             p(E_r)\le e^{-[(1-2\alpha)d-\epsilon]t}.
$$
只须在该词上取平稳荷律对真空的对数似然超过右侧所列线性门槛的事件。二值相对熵下界给 $D_{C_r}\ge((1-2\alpha)d-\epsilon)t-o(t)$。任取 $\alpha,\epsilon$ 后应用 (2) 即得 (4)。

对 (5)，在 $E_r$ 上密度低于 $e^{(d-\delta)t}$ 的转移质量至多 $e^{(d-\delta)t}p(E_r)$，只要 $\alpha,\epsilon$ 充分小即趋零。对任一概率密度，负对数的负尾按自身加权后由指数尾控制，准确地说是 $\Pr_L(\log L<-a)\le e^{-a}$。故两式在 $d$ 以下的期望缺损趋零，结合 (4) 给出另一侧的期望缺损也趋零。

特别地，若本侧事件 $F_r$ 在真空律给定 $C_r$ 后的概率至多为 $e^{-\eta t}$，$\eta>0$ 固定，则 $\lambda_r^\pm(F_r)\to0$。同一断言允许此条件上界只在转移质量趋一的公共环上成立。可由 (4) 对条件二值事件使用相对熵下界，也可用 (5) 先截断条件似然。

## 两侧独立取样时

给定 $C_r$，另从 $\lambda_r^+,\lambda_r^-$ 的相应条件律**独立**取样。参考律先按真空取 $C_r$ 再按两份真空条件律独立抽两侧。新配对相对这份参考的熵正是 $D_++D_- - D_{C_r}=dt+o(t)$。不能把它直接当成给定共同环的实际两孔配对或普通真空。在真空中，只有给定整张时零面后两半才条件独立。共同环以外两孔的记录仍须匹配，两个条件积即使在对数尺度有界也未给出实际两侧联合的等价性。
